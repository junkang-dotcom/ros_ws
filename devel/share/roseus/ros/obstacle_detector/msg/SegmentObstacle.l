;; Auto-generated. Do not edit!


(when (boundp 'obstacle_detector::SegmentObstacle)
  (if (not (find-package "OBSTACLE_DETECTOR"))
    (make-package "OBSTACLE_DETECTOR"))
  (shadow 'SegmentObstacle (find-package "OBSTACLE_DETECTOR")))
(unless (find-package "OBSTACLE_DETECTOR::SEGMENTOBSTACLE")
  (make-package "OBSTACLE_DETECTOR::SEGMENTOBSTACLE"))

(in-package "ROS")
;;//! \htmlinclude SegmentObstacle.msg.html
(if (not (find-package "GEOMETRY_MSGS"))
  (ros::roseus-add-msgs "geometry_msgs"))


(defclass obstacle_detector::SegmentObstacle
  :super ros::object
  :slots (_first_point _first_point_velocity _last_point _last_point_velocity ))

(defmethod obstacle_detector::SegmentObstacle
  (:init
   (&key
    ((:first_point __first_point) (instance geometry_msgs::Point :init))
    ((:first_point_velocity __first_point_velocity) (instance geometry_msgs::Vector3 :init))
    ((:last_point __last_point) (instance geometry_msgs::Point :init))
    ((:last_point_velocity __last_point_velocity) (instance geometry_msgs::Vector3 :init))
    )
   (send-super :init)
   (setq _first_point __first_point)
   (setq _first_point_velocity __first_point_velocity)
   (setq _last_point __last_point)
   (setq _last_point_velocity __last_point_velocity)
   self)
  (:first_point
   (&rest __first_point)
   (if (keywordp (car __first_point))
       (send* _first_point __first_point)
     (progn
       (if __first_point (setq _first_point (car __first_point)))
       _first_point)))
  (:first_point_velocity
   (&rest __first_point_velocity)
   (if (keywordp (car __first_point_velocity))
       (send* _first_point_velocity __first_point_velocity)
     (progn
       (if __first_point_velocity (setq _first_point_velocity (car __first_point_velocity)))
       _first_point_velocity)))
  (:last_point
   (&rest __last_point)
   (if (keywordp (car __last_point))
       (send* _last_point __last_point)
     (progn
       (if __last_point (setq _last_point (car __last_point)))
       _last_point)))
  (:last_point_velocity
   (&rest __last_point_velocity)
   (if (keywordp (car __last_point_velocity))
       (send* _last_point_velocity __last_point_velocity)
     (progn
       (if __last_point_velocity (setq _last_point_velocity (car __last_point_velocity)))
       _last_point_velocity)))
  (:serialization-length
   ()
   (+
    ;; geometry_msgs/Point _first_point
    (send _first_point :serialization-length)
    ;; geometry_msgs/Vector3 _first_point_velocity
    (send _first_point_velocity :serialization-length)
    ;; geometry_msgs/Point _last_point
    (send _last_point :serialization-length)
    ;; geometry_msgs/Vector3 _last_point_velocity
    (send _last_point_velocity :serialization-length)
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; geometry_msgs/Point _first_point
       (send _first_point :serialize s)
     ;; geometry_msgs/Vector3 _first_point_velocity
       (send _first_point_velocity :serialize s)
     ;; geometry_msgs/Point _last_point
       (send _last_point :serialize s)
     ;; geometry_msgs/Vector3 _last_point_velocity
       (send _last_point_velocity :serialize s)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; geometry_msgs/Point _first_point
     (send _first_point :deserialize buf ptr-) (incf ptr- (send _first_point :serialization-length))
   ;; geometry_msgs/Vector3 _first_point_velocity
     (send _first_point_velocity :deserialize buf ptr-) (incf ptr- (send _first_point_velocity :serialization-length))
   ;; geometry_msgs/Point _last_point
     (send _last_point :deserialize buf ptr-) (incf ptr- (send _last_point :serialization-length))
   ;; geometry_msgs/Vector3 _last_point_velocity
     (send _last_point_velocity :deserialize buf ptr-) (incf ptr- (send _last_point_velocity :serialization-length))
   ;;
   self)
  )

(setf (get obstacle_detector::SegmentObstacle :md5sum-) "f466a29375efee915981da1f815882f7")
(setf (get obstacle_detector::SegmentObstacle :datatype-) "obstacle_detector/SegmentObstacle")
(setf (get obstacle_detector::SegmentObstacle :definition-)
      "geometry_msgs/Point first_point
geometry_msgs/Vector3 first_point_velocity
geometry_msgs/Point last_point
geometry_msgs/Vector3 last_point_velocity

================================================================================
MSG: geometry_msgs/Point
# This contains the position of a point in free space
float64 x
float64 y
float64 z

================================================================================
MSG: geometry_msgs/Vector3
# This represents a vector in free space. 
# It is only meant to represent a direction. Therefore, it does not
# make sense to apply a translation to it (e.g., when applying a 
# generic rigid transformation to a Vector3, tf2 will only apply the
# rotation). If you want your data to be translatable too, use the
# geometry_msgs/Point message instead.

float64 x
float64 y
float64 z
")



(provide :obstacle_detector/SegmentObstacle "f466a29375efee915981da1f815882f7")


