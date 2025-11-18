// Auto-generated. Do not edit!

// (in-package obstacle_detector.msg)


"use strict";

const _serializer = _ros_msg_utils.Serialize;
const _arraySerializer = _serializer.Array;
const _deserializer = _ros_msg_utils.Deserialize;
const _arrayDeserializer = _deserializer.Array;
const _finder = _ros_msg_utils.Find;
const _getByteLength = _ros_msg_utils.getByteLength;
let geometry_msgs = _finder('geometry_msgs');

//-----------------------------------------------------------

class SegmentObstacle {
  constructor(initObj={}) {
    if (initObj === null) {
      // initObj === null is a special case for deserialization where we don't initialize fields
      this.first_point = null;
      this.first_point_velocity = null;
      this.last_point = null;
      this.last_point_velocity = null;
    }
    else {
      if (initObj.hasOwnProperty('first_point')) {
        this.first_point = initObj.first_point
      }
      else {
        this.first_point = new geometry_msgs.msg.Point();
      }
      if (initObj.hasOwnProperty('first_point_velocity')) {
        this.first_point_velocity = initObj.first_point_velocity
      }
      else {
        this.first_point_velocity = new geometry_msgs.msg.Vector3();
      }
      if (initObj.hasOwnProperty('last_point')) {
        this.last_point = initObj.last_point
      }
      else {
        this.last_point = new geometry_msgs.msg.Point();
      }
      if (initObj.hasOwnProperty('last_point_velocity')) {
        this.last_point_velocity = initObj.last_point_velocity
      }
      else {
        this.last_point_velocity = new geometry_msgs.msg.Vector3();
      }
    }
  }

  static serialize(obj, buffer, bufferOffset) {
    // Serializes a message object of type SegmentObstacle
    // Serialize message field [first_point]
    bufferOffset = geometry_msgs.msg.Point.serialize(obj.first_point, buffer, bufferOffset);
    // Serialize message field [first_point_velocity]
    bufferOffset = geometry_msgs.msg.Vector3.serialize(obj.first_point_velocity, buffer, bufferOffset);
    // Serialize message field [last_point]
    bufferOffset = geometry_msgs.msg.Point.serialize(obj.last_point, buffer, bufferOffset);
    // Serialize message field [last_point_velocity]
    bufferOffset = geometry_msgs.msg.Vector3.serialize(obj.last_point_velocity, buffer, bufferOffset);
    return bufferOffset;
  }

  static deserialize(buffer, bufferOffset=[0]) {
    //deserializes a message object of type SegmentObstacle
    let len;
    let data = new SegmentObstacle(null);
    // Deserialize message field [first_point]
    data.first_point = geometry_msgs.msg.Point.deserialize(buffer, bufferOffset);
    // Deserialize message field [first_point_velocity]
    data.first_point_velocity = geometry_msgs.msg.Vector3.deserialize(buffer, bufferOffset);
    // Deserialize message field [last_point]
    data.last_point = geometry_msgs.msg.Point.deserialize(buffer, bufferOffset);
    // Deserialize message field [last_point_velocity]
    data.last_point_velocity = geometry_msgs.msg.Vector3.deserialize(buffer, bufferOffset);
    return data;
  }

  static getMessageSize(object) {
    return 96;
  }

  static datatype() {
    // Returns string type for a message object
    return 'obstacle_detector/SegmentObstacle';
  }

  static md5sum() {
    //Returns md5sum for a message object
    return 'f466a29375efee915981da1f815882f7';
  }

  static messageDefinition() {
    // Returns full string definition for message
    return `
    geometry_msgs/Point first_point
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
    `;
  }

  static Resolve(msg) {
    // deep-construct a valid message object instance of whatever was passed in
    if (typeof msg !== 'object' || msg === null) {
      msg = {};
    }
    const resolved = new SegmentObstacle(null);
    if (msg.first_point !== undefined) {
      resolved.first_point = geometry_msgs.msg.Point.Resolve(msg.first_point)
    }
    else {
      resolved.first_point = new geometry_msgs.msg.Point()
    }

    if (msg.first_point_velocity !== undefined) {
      resolved.first_point_velocity = geometry_msgs.msg.Vector3.Resolve(msg.first_point_velocity)
    }
    else {
      resolved.first_point_velocity = new geometry_msgs.msg.Vector3()
    }

    if (msg.last_point !== undefined) {
      resolved.last_point = geometry_msgs.msg.Point.Resolve(msg.last_point)
    }
    else {
      resolved.last_point = new geometry_msgs.msg.Point()
    }

    if (msg.last_point_velocity !== undefined) {
      resolved.last_point_velocity = geometry_msgs.msg.Vector3.Resolve(msg.last_point_velocity)
    }
    else {
      resolved.last_point_velocity = new geometry_msgs.msg.Vector3()
    }

    return resolved;
    }
};

module.exports = SegmentObstacle;
