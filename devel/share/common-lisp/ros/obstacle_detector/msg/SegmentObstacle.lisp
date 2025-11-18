; Auto-generated. Do not edit!


(cl:in-package obstacle_detector-msg)


;//! \htmlinclude SegmentObstacle.msg.html

(cl:defclass <SegmentObstacle> (roslisp-msg-protocol:ros-message)
  ((first_point
    :reader first_point
    :initarg :first_point
    :type geometry_msgs-msg:Point
    :initform (cl:make-instance 'geometry_msgs-msg:Point))
   (first_point_velocity
    :reader first_point_velocity
    :initarg :first_point_velocity
    :type geometry_msgs-msg:Vector3
    :initform (cl:make-instance 'geometry_msgs-msg:Vector3))
   (last_point
    :reader last_point
    :initarg :last_point
    :type geometry_msgs-msg:Point
    :initform (cl:make-instance 'geometry_msgs-msg:Point))
   (last_point_velocity
    :reader last_point_velocity
    :initarg :last_point_velocity
    :type geometry_msgs-msg:Vector3
    :initform (cl:make-instance 'geometry_msgs-msg:Vector3)))
)

(cl:defclass SegmentObstacle (<SegmentObstacle>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <SegmentObstacle>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'SegmentObstacle)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name obstacle_detector-msg:<SegmentObstacle> is deprecated: use obstacle_detector-msg:SegmentObstacle instead.")))

(cl:ensure-generic-function 'first_point-val :lambda-list '(m))
(cl:defmethod first_point-val ((m <SegmentObstacle>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader obstacle_detector-msg:first_point-val is deprecated.  Use obstacle_detector-msg:first_point instead.")
  (first_point m))

(cl:ensure-generic-function 'first_point_velocity-val :lambda-list '(m))
(cl:defmethod first_point_velocity-val ((m <SegmentObstacle>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader obstacle_detector-msg:first_point_velocity-val is deprecated.  Use obstacle_detector-msg:first_point_velocity instead.")
  (first_point_velocity m))

(cl:ensure-generic-function 'last_point-val :lambda-list '(m))
(cl:defmethod last_point-val ((m <SegmentObstacle>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader obstacle_detector-msg:last_point-val is deprecated.  Use obstacle_detector-msg:last_point instead.")
  (last_point m))

(cl:ensure-generic-function 'last_point_velocity-val :lambda-list '(m))
(cl:defmethod last_point_velocity-val ((m <SegmentObstacle>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader obstacle_detector-msg:last_point_velocity-val is deprecated.  Use obstacle_detector-msg:last_point_velocity instead.")
  (last_point_velocity m))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <SegmentObstacle>) ostream)
  "Serializes a message object of type '<SegmentObstacle>"
  (roslisp-msg-protocol:serialize (cl:slot-value msg 'first_point) ostream)
  (roslisp-msg-protocol:serialize (cl:slot-value msg 'first_point_velocity) ostream)
  (roslisp-msg-protocol:serialize (cl:slot-value msg 'last_point) ostream)
  (roslisp-msg-protocol:serialize (cl:slot-value msg 'last_point_velocity) ostream)
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <SegmentObstacle>) istream)
  "Deserializes a message object of type '<SegmentObstacle>"
  (roslisp-msg-protocol:deserialize (cl:slot-value msg 'first_point) istream)
  (roslisp-msg-protocol:deserialize (cl:slot-value msg 'first_point_velocity) istream)
  (roslisp-msg-protocol:deserialize (cl:slot-value msg 'last_point) istream)
  (roslisp-msg-protocol:deserialize (cl:slot-value msg 'last_point_velocity) istream)
  msg
)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<SegmentObstacle>)))
  "Returns string type for a message object of type '<SegmentObstacle>"
  "obstacle_detector/SegmentObstacle")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'SegmentObstacle)))
  "Returns string type for a message object of type 'SegmentObstacle"
  "obstacle_detector/SegmentObstacle")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<SegmentObstacle>)))
  "Returns md5sum for a message object of type '<SegmentObstacle>"
  "f466a29375efee915981da1f815882f7")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'SegmentObstacle)))
  "Returns md5sum for a message object of type 'SegmentObstacle"
  "f466a29375efee915981da1f815882f7")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<SegmentObstacle>)))
  "Returns full string definition for message of type '<SegmentObstacle>"
  (cl:format cl:nil "geometry_msgs/Point first_point~%geometry_msgs/Vector3 first_point_velocity~%geometry_msgs/Point last_point~%geometry_msgs/Vector3 last_point_velocity~%~%================================================================================~%MSG: geometry_msgs/Point~%# This contains the position of a point in free space~%float64 x~%float64 y~%float64 z~%~%================================================================================~%MSG: geometry_msgs/Vector3~%# This represents a vector in free space. ~%# It is only meant to represent a direction. Therefore, it does not~%# make sense to apply a translation to it (e.g., when applying a ~%# generic rigid transformation to a Vector3, tf2 will only apply the~%# rotation). If you want your data to be translatable too, use the~%# geometry_msgs/Point message instead.~%~%float64 x~%float64 y~%float64 z~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'SegmentObstacle)))
  "Returns full string definition for message of type 'SegmentObstacle"
  (cl:format cl:nil "geometry_msgs/Point first_point~%geometry_msgs/Vector3 first_point_velocity~%geometry_msgs/Point last_point~%geometry_msgs/Vector3 last_point_velocity~%~%================================================================================~%MSG: geometry_msgs/Point~%# This contains the position of a point in free space~%float64 x~%float64 y~%float64 z~%~%================================================================================~%MSG: geometry_msgs/Vector3~%# This represents a vector in free space. ~%# It is only meant to represent a direction. Therefore, it does not~%# make sense to apply a translation to it (e.g., when applying a ~%# generic rigid transformation to a Vector3, tf2 will only apply the~%# rotation). If you want your data to be translatable too, use the~%# geometry_msgs/Point message instead.~%~%float64 x~%float64 y~%float64 z~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <SegmentObstacle>))
  (cl:+ 0
     (roslisp-msg-protocol:serialization-length (cl:slot-value msg 'first_point))
     (roslisp-msg-protocol:serialization-length (cl:slot-value msg 'first_point_velocity))
     (roslisp-msg-protocol:serialization-length (cl:slot-value msg 'last_point))
     (roslisp-msg-protocol:serialization-length (cl:slot-value msg 'last_point_velocity))
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <SegmentObstacle>))
  "Converts a ROS message object to a list"
  (cl:list 'SegmentObstacle
    (cl:cons ':first_point (first_point msg))
    (cl:cons ':first_point_velocity (first_point_velocity msg))
    (cl:cons ':last_point (last_point msg))
    (cl:cons ':last_point_velocity (last_point_velocity msg))
))
