#!/usr/bin/env python3

import math
from typing import List, Optional, Sequence, Tuple

import rospy
from geometry_msgs.msg import Point, Vector3
from obstacle_detector.msg import CircleObstacle, Obstacles
from sensor_msgs.msg import LaserScan
from visualization_msgs.msg import Marker, MarkerArray


Point2D = Tuple[float, float]


class RobbercornDetector:
    def __init__(self) -> None:
        self.frame_id = rospy.get_param("~frame_id", "laser")
        self.cluster_distance = rospy.get_param("~cluster_distance", 0.25)
        self.min_cluster_size = rospy.get_param("~min_cluster_size", 3)
        self.max_cluster_size = rospy.get_param("~max_cluster_size", 40)
        self.min_range = rospy.get_param("~min_range", 0.1)
        self.max_range = rospy.get_param("~max_range", 6.0)
        self.estimated_radius = rospy.get_param("~cone_radius", 0.15)
        self.publish_empty = rospy.get_param("~publish_empty", True)
        self.marker_topic = rospy.get_param("~marker_topic", "/robbercorn_detector/markers")
        self.marker_scale = rospy.get_param("~marker_scale", 0.3)

        self.pub = rospy.Publisher(
            "/obstacle_detector", Obstacles, queue_size=10
        )
        self.marker_pub = rospy.Publisher(
            self.marker_topic, MarkerArray, queue_size=10
        )
        self.sub = rospy.Subscriber(
            "/scan", LaserScan, self._scan_callback, queue_size=1
        )

    def _scan_callback(self, scan: LaserScan) -> None:
        circles = self._extract_circles(scan)
        if not circles and not self.publish_empty:
            return

        msg = Obstacles()
        msg.header.stamp = scan.header.stamp
        msg.header.frame_id = scan.header.frame_id or self.frame_id
        msg.circles = circles
        self.pub.publish(msg)
        self.marker_pub.publish(self._circles_to_markers(msg.circles, msg.header))

    def _extract_circles(self, scan: LaserScan) -> List[CircleObstacle]:
        clusters = self._cluster_scan(scan)
        circles = [self._cluster_to_circle(cluster) for cluster in clusters]
        return [circle for circle in circles if circle is not None]

    def _cluster_scan(self, scan: LaserScan) -> List[List[Point2D]]:
        clusters: List[List[Point2D]] = []
        current: List[Point2D] = []
        prev_point: Optional[Point2D] = None

        for idx, rng in enumerate(scan.ranges):
            if not self._range_valid(rng):
                prev_point = None
                current = self._finalize_cluster(current, clusters)
                continue

            angle = scan.angle_min + idx * scan.angle_increment
            pt = (math.cos(angle) * rng, math.sin(angle) * rng)

            if prev_point is not None:
                if self._distance(prev_point, pt) > self.cluster_distance:
                    current = self._finalize_cluster(current, clusters)
            current.append(pt)
            prev_point = pt

        self._finalize_cluster(current, clusters)
        return clusters

    def _cluster_to_circle(
        self, cluster: Sequence[Point2D]
    ) -> Optional[CircleObstacle]:
        if not cluster:
            return None

        cx = sum(p[0] for p in cluster) / len(cluster)
        cy = sum(p[1] for p in cluster) / len(cluster)
        radius = self._estimate_radius(cluster, cx, cy)

        circle = CircleObstacle()
        circle.center = Point(x=cx, y=cy, z=0.0)

        if hasattr(circle, "velocity"):
            circle.velocity = Vector3(x=0.0, y=0.0, z=0.0)

        if hasattr(circle, "radius"):
            circle.radius = radius
        if hasattr(circle, "true_radius"):
            circle.true_radius = self.estimated_radius
        if hasattr(circle, "heading"):
            circle.heading = math.atan2(cy, cx)
        if hasattr(circle, "confidence"):
            circle.confidence = 1.0

        return circle

    def _estimate_radius(
        self, cluster: Sequence[Point2D], cx: float, cy: float
    ) -> float:
        if not cluster:
            return self.estimated_radius
        spread = sum(
            self._distance((cx, cy), point) for point in cluster
        ) / len(cluster)
        if spread <= 1e-3:
            return self.estimated_radius
        return min(max(spread, 0.05), 0.5)

    def _finalize_cluster(
        self, current: List[Point2D], clusters: List[List[Point2D]]
    ) -> List[Point2D]:
        if self.min_cluster_size <= len(current) <= self.max_cluster_size:
            clusters.append(list(current))
        return []

    def _range_valid(self, rng: float) -> bool:
        if math.isinf(rng) or math.isnan(rng):
            return False
        return self.min_range <= rng <= self.max_range

    @staticmethod
    def _distance(a: Point2D, b: Point2D) -> float:
        return math.hypot(a[0] - b[0], a[1] - b[1])

    def _circles_to_markers(self, circles: Sequence[CircleObstacle], header) -> MarkerArray:
        markers = MarkerArray()

        delete_all = Marker()
        delete_all.header.stamp = header.stamp
        delete_all.header.frame_id = header.frame_id or self.frame_id
        delete_all.ns = "robbercorn"
        delete_all.id = 0
        delete_all.action = Marker.DELETEALL
        markers.markers.append(delete_all)

        for idx, circle in enumerate(circles, start=1):
            marker = Marker()
            marker.header.stamp = header.stamp
            marker.header.frame_id = header.frame_id or self.frame_id
            marker.ns = "robbercorn"
            marker.id = idx
            marker.type = Marker.SPHERE
            marker.action = Marker.ADD
            marker.pose.position = circle.center
            marker.pose.orientation.w = 1.0
            radius = getattr(circle, "radius", self.estimated_radius)
            diameter = max(radius * 2.0, 0.05)
            marker.scale.x = diameter
            marker.scale.y = diameter
            marker.scale.z = self.marker_scale
            marker.color.r = 1.0
            marker.color.g = 0.5
            marker.color.b = 0.0
            marker.color.a = 0.9
            markers.markers.append(marker)

        return markers


def main() -> None:
    rospy.init_node("robbercorn_detector")
    detector = RobbercornDetector()
    rospy.loginfo("robbercorn_detector node started.")
    rospy.spin()


if __name__ == "__main__":
    main()
