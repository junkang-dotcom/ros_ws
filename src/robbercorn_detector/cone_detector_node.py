#!/usr/bin/env python3
"""ROS 1 LaserScan-to-obstacle converter specialized for rubber cones."""

import math
from typing import List, Optional, Tuple

import rospy
from geometry_msgs.msg import Point, Vector3
from obstacle_detector.msg import CircleObstacle, Obstacles
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Header
from visualization_msgs.msg import Marker, MarkerArray

Point2D = Tuple[float, float]


class RubberConeDetector:
    """Clusters LaserScan points, fits small circles, and publishes cone detections."""

    def __init__(self) -> None:
        self.scan_topic = rospy.get_param('~scan_topic', '/scan')
        self.obstacle_topic = rospy.get_param('~obstacle_topic', '/obstacle_detector')
        self.marker_input_topic = rospy.get_param('~marker_input_topic', '')
        self._min_range = rospy.get_param('~min_range', 0.1)
        self._max_range = rospy.get_param('~max_range', 6.0)
        self._cluster_epsilon = rospy.get_param('~cluster_epsilon', 0.25)
        self._min_cluster_size = int(rospy.get_param('~min_cluster_size', 3))
        self._max_cluster_size = int(rospy.get_param('~max_cluster_size', 40))
        self._min_cluster_radius = rospy.get_param('~min_cluster_radius', 0.03)
        self._max_cluster_radius = rospy.get_param('~max_cluster_radius', 0.35)
        self._max_cluster_span = rospy.get_param('~max_cluster_span', 0.45)
        self._split_gap_factor = rospy.get_param('~split_gap_factor', 1.3)
        self._max_range_jump = rospy.get_param('~max_range_jump', 0.4)
        self._frame_id = rospy.get_param('~frame_id', 'laser')
        self.marker_topic = rospy.get_param('~marker_topic', '/cone_detector/markers')
        self._min_detection_angle = rospy.get_param('~min_detection_angle', -math.pi / 6.0)
        self._max_detection_angle = rospy.get_param('~max_detection_angle', math.pi / 6.0)
        if self._min_detection_angle > self._max_detection_angle:
            self._min_detection_angle, self._max_detection_angle = (
                self._max_detection_angle,
                self._min_detection_angle,
            )
        self._crop_angle_min = rospy.get_param('~crop_angle_min', None)
        self._crop_angle_max = rospy.get_param('~crop_angle_max', None)
        self.cropped_scan_topic = rospy.get_param('~cropped_scan_topic', '')

        self.scan_sub = rospy.Subscriber(self.scan_topic, LaserScan, self._scan_callback, queue_size=10)
        self.obstacle_pub = rospy.Publisher(self.obstacle_topic, Obstacles, queue_size=10)
        self.marker_pub = rospy.Publisher(self.marker_topic, MarkerArray, queue_size=10)
        self.cropped_scan_pub = None
        if self.cropped_scan_topic:
            self.cropped_scan_pub = rospy.Publisher(self.cropped_scan_topic, LaserScan, queue_size=10)
        self.marker_input_sub = None
        if self.marker_input_topic:
            self.marker_input_sub = rospy.Subscriber(
                self.marker_input_topic, MarkerArray, self._marker_array_callback, queue_size=1
            )

        rospy.loginfo(
            'Publishing rubber cone detections from %s to %s',
            self.scan_topic,
            self.obstacle_topic,
        )

    def _scan_callback(self, scan: LaserScan) -> None:
        working_scan = self._crop_scan(scan)
        circles = self._extract_cones(working_scan)
        msg_circles = [self._circle_to_msg(circle) for circle in circles]
        header = Header()
        header.stamp = scan.header.stamp
        header.frame_id = scan.header.frame_id or self._frame_id
        self._publish_obstacles(msg_circles, header)

    def _marker_array_callback(self, markers: MarkerArray) -> None:
        msg_circles: List[CircleObstacle] = []
        header = Header()
        header.frame_id = self._frame_id
        header.stamp = rospy.Time.now()

        for marker in markers.markers:
            if marker.action in (Marker.DELETE, Marker.DELETEALL):
                continue
            if marker.header.frame_id:
                header.frame_id = marker.header.frame_id
            if marker.header.stamp.to_sec() > 0:
                header.stamp = marker.header.stamp

            circle = CircleObstacle()
            circle.center = Point(
                x=marker.pose.position.x,
                y=marker.pose.position.y,
                z=marker.pose.position.z,
            )
            circle.velocity = Vector3(x=0.0, y=0.0, z=0.0)
            if not self._angle_in_fov(math.atan2(circle.center.y, circle.center.x)):
                continue
            diameter = max(marker.scale.x, marker.scale.y, self._min_cluster_radius * 2.0, 0.05)
            inferred_radius = 0.5 * diameter
            circle.radius = inferred_radius
            circle.true_radius = inferred_radius
            circle.confidence = 1.0
            msg_circles.append(circle)

        self._publish_obstacles(msg_circles, header)

    def _extract_cones(self, scan: LaserScan) -> List[Tuple[float, float, float, int]]:
        clusters: List[List[Point2D]] = []
        current_cluster: List[Point2D] = []
        prev_point: Optional[Point2D] = None
        prev_range: Optional[float] = None

        for idx, range_value in enumerate(scan.ranges):
            angle = scan.angle_min + idx * scan.angle_increment
            if not self._angle_in_fov(angle):
                self._commit_cluster(current_cluster, clusters)
                current_cluster = []
                prev_point = None
                prev_range = None
                continue

            if math.isfinite(range_value) and self._min_range <= range_value <= self._max_range:
                point = (
                    range_value * math.cos(angle),
                    range_value * math.sin(angle),
                )
                if not current_cluster:
                    current_cluster = [point]
                else:
                    assert prev_point is not None
                    if prev_range is not None and abs(range_value - prev_range) > self._max_range_jump:
                        self._commit_cluster(current_cluster, clusters)
                        current_cluster = [point]
                    else:
                        if self._point_distance(prev_point, point) <= self._cluster_epsilon:
                            if self._cluster_radius(current_cluster + [point]) <= self._max_cluster_radius:
                                current_cluster.append(point)
                            else:
                                self._commit_cluster(current_cluster, clusters)
                                current_cluster = [point]
                        else:
                            self._commit_cluster(current_cluster, clusters)
                            current_cluster = [point]
                prev_point = point
                prev_range = range_value
            else:
                self._commit_cluster(current_cluster, clusters)
                current_cluster = []
                prev_point = None
                prev_range = None

        self._commit_cluster(current_cluster, clusters)

        refined_clusters = []
        for cluster in clusters:
            refined_clusters.extend(self._split_cluster(cluster))

        cone_circles: List[Tuple[float, float, float, int]] = []
        for cluster in refined_clusters:
            if not (self._min_cluster_size <= len(cluster) <= self._max_cluster_size):
                continue
            center_x = sum(pt[0] for pt in cluster) / len(cluster)
            center_y = sum(pt[1] for pt in cluster) / len(cluster)
            radius = max(self._min_cluster_radius, self._cluster_radius(cluster, (center_x, center_y)))
            if radius > self._max_cluster_radius:
                continue
            cone_circles.append((center_x, center_y, radius, len(cluster)))

        return cone_circles

    @staticmethod
    def _commit_cluster(cluster: List[Point2D], clusters: List[List[Point2D]]) -> None:
        if cluster:
            clusters.append(list(cluster))

    @staticmethod
    def _point_distance(a: Point2D, b: Point2D) -> float:
        return math.hypot(a[0] - b[0], a[1] - b[1])

    def _cluster_radius(self, cluster: List[Point2D], cached_center: Optional[Point2D] = None) -> float:
        if not cluster:
            return 0.0
        if cached_center is None:
            cx = sum(pt[0] for pt in cluster) / len(cluster)
            cy = sum(pt[1] for pt in cluster) / len(cluster)
        else:
            cx, cy = cached_center
        return max(self._point_distance((cx, cy), pt) for pt in cluster)

    def _circle_to_msg(self, circle: Tuple[float, float, float, int]) -> CircleObstacle:
        cx, cy, radius, count = circle
        msg = CircleObstacle()
        msg.center = Point(x=cx, y=cy, z=0.0)
        msg.velocity = Vector3(x=0.0, y=0.0, z=0.0)
        msg.radius = radius
        msg.true_radius = radius
        msg.confidence = min(1.0, count / float(max(self._max_cluster_size, 1)))
        return msg

    def _publish_obstacles(self, circles: List[CircleObstacle], header: Header) -> None:
        msg = Obstacles()
        msg.header = header
        msg.circles = circles
        msg.segments = []
        self.obstacle_pub.publish(msg)
        self.marker_pub.publish(self._circles_to_markers(msg.circles, header))

    def _circles_to_markers(self, circles: List[CircleObstacle], header: Header) -> MarkerArray:
        markers = MarkerArray()
        frame_id = header.frame_id or self._frame_id
        stamp = header.stamp if header.stamp != rospy.Time() else rospy.Time.now()

        delete_all = Marker()
        delete_all.header.frame_id = frame_id
        delete_all.header.stamp = stamp
        delete_all.ns = 'rubber_cones'
        delete_all.id = 0
        delete_all.action = Marker.DELETEALL
        markers.markers.append(delete_all)

        for idx, circle in enumerate(circles):
            marker = Marker()
            marker.header.frame_id = frame_id
            marker.header.stamp = stamp
            marker.ns = 'rubber_cones'
            marker.id = idx + 1
            marker.type = Marker.SPHERE
            marker.action = Marker.ADD
            marker.pose.position = circle.center
            marker.pose.orientation.w = 1.0
            diameter = max(circle.radius * 2.0, 0.05)
            marker.scale.x = diameter
            marker.scale.y = diameter
            marker.scale.z = 0.3
            marker.color.r = 1.0
            marker.color.g = 0.5
            marker.color.b = 0.0
            marker.color.a = 0.8
            markers.markers.append(marker)

        return markers

    def _split_cluster(self, cluster: List[Point2D]) -> List[List[Point2D]]:
        """Recursively split clusters whose radius grew too large."""
        if len(cluster) <= self._min_cluster_size:
            return [cluster]

        cx = sum(pt[0] for pt in cluster) / len(cluster)
        cy = sum(pt[1] for pt in cluster) / len(cluster)
        radius = self._cluster_radius(cluster, (cx, cy))
        span = self._cluster_span(cluster)
        if radius <= self._max_cluster_radius and span <= self._max_cluster_span:
            return [cluster]

        split_parts = self._split_by_projection(cluster)
        if not split_parts:
            # Last resort: chunk the cluster to avoid publishing a giant cone.
            chunks = self._chunk_cluster(cluster)
            return chunks if chunks else [cluster]

        result: List[List[Point2D]] = []
        for part in split_parts:
            result.extend(self._split_cluster(part))
        return result

    def _split_by_projection(self, cluster: List[Point2D]) -> Optional[List[List[Point2D]]]:
        """Split cluster along the axis defined by its farthest pair of points."""
        if len(cluster) < self._min_cluster_size * 2:
            return None

        a_idx, b_idx = self._farthest_pair(cluster)
        if a_idx is None or b_idx is None:
            return None

        a = cluster[a_idx]
        b = cluster[b_idx]
        direction = (b[0] - a[0], b[1] - a[1])
        norm = math.hypot(direction[0], direction[1])
        if norm < 1e-6:
            return None
        direction = (direction[0] / norm, direction[1] / norm)

        projections = []
        for point in cluster:
            offset = (point[0] - a[0], point[1] - a[1])
            proj = offset[0] * direction[0] + offset[1] * direction[1]
            projections.append((proj, point))

        projections.sort(key=lambda item: item[0])

        gap_threshold = max(self._cluster_epsilon * self._split_gap_factor, 0.05)
        best_split: Optional[int] = None
        best_gap = 0.0

        for i in range(1, len(projections)):
            gap = projections[i][0] - projections[i - 1][0]
            if gap > gap_threshold and gap > best_gap:
                left_size = i
                right_size = len(projections) - i
                if left_size >= self._min_cluster_size and right_size >= self._min_cluster_size:
                    best_gap = gap
                    best_split = i

        if best_split is None:
            return None

        left_points = [item[1] for item in projections[:best_split]]
        right_points = [item[1] for item in projections[best_split:]]
        return [left_points, right_points]

    def _farthest_pair(self, cluster: List[Point2D]) -> Tuple[Optional[int], Optional[int]]:
        """Return indices of the farthest pair of points inside the cluster."""
        if len(cluster) < 2:
            return (None, None)
        best_i = None
        best_j = None
        best_dist = -1.0
        for i in range(len(cluster)):
            for j in range(i + 1, len(cluster)):
                dist = self._point_distance(cluster[i], cluster[j])
                if dist > best_dist:
                    best_dist = dist
                    best_i = i
                    best_j = j
        return (best_i, best_j)

    def _chunk_cluster(self, cluster: List[Point2D]) -> List[List[Point2D]]:
        """Split cluster into chunks no larger than the configured max cluster size."""
        raw_chunks: List[List[Point2D]] = []
        current: List[Point2D] = []
        for point in cluster:
            current.append(point)
            if len(current) >= self._max_cluster_size:
                raw_chunks.append(current)
                current = []
        if current:
            raw_chunks.append(current)

        return [chunk for chunk in raw_chunks if len(chunk) >= self._min_cluster_size]

    def _angle_in_fov(self, angle: float) -> bool:
        """Return True if the bearing lies inside the configured forward FOV."""
        return self._min_detection_angle <= angle <= self._max_detection_angle

    def _cluster_span(self, cluster: List[Point2D]) -> float:
        """Compute maximum pairwise distance inside the cluster."""
        if len(cluster) < 2:
            return 0.0
        span = 0.0
        for i in range(len(cluster)):
            for j in range(i + 1, len(cluster)):
                span = max(span, self._point_distance(cluster[i], cluster[j]))
        return span

    def _crop_scan(self, scan: LaserScan) -> LaserScan:
        """Return the original scan or a cropped copy limited to the configured angles."""
        if self._crop_angle_min is None and self._crop_angle_max is None:
            return scan

        crop_min = self._crop_angle_min if self._crop_angle_min is not None else scan.angle_min
        crop_max = self._crop_angle_max if self._crop_angle_max is not None else scan.angle_max
        crop_min = max(crop_min, scan.angle_min)
        crop_max = min(crop_max, scan.angle_max)
        if crop_min >= crop_max:
            return scan

        total_points = len(scan.ranges)
        if total_points == 0:
            return scan

        start_idx = max(0, int(math.floor((crop_min - scan.angle_min) / scan.angle_increment)))
        end_idx = min(total_points - 1, int(math.floor((crop_max - scan.angle_min) / scan.angle_increment)))
        if start_idx >= end_idx:
            return scan

        new_scan = LaserScan()
        new_scan.header = scan.header
        new_scan.angle_increment = scan.angle_increment
        new_scan.time_increment = scan.time_increment
        new_scan.scan_time = scan.scan_time
        new_scan.range_min = scan.range_min
        new_scan.range_max = scan.range_max
        new_scan.angle_min = scan.angle_min + start_idx * scan.angle_increment
        new_scan.angle_max = scan.angle_min + end_idx * scan.angle_increment
        new_scan.ranges = scan.ranges[start_idx : end_idx + 1]
        if len(scan.intensities) == total_points:
            new_scan.intensities = scan.intensities[start_idx : end_idx + 1]
        else:
            new_scan.intensities = []

        if self.cropped_scan_pub:
            self.cropped_scan_pub.publish(new_scan)

        return new_scan


def main() -> None:
    rospy.init_node('rubber_cone_detector')
    detector = RubberConeDetector()
    rospy.spin()


if __name__ == '__main__':
    main()
