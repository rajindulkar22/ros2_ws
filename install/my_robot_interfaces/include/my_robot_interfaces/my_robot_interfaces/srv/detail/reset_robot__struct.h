// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from my_robot_interfaces:srv/ResetRobot.idl
// generated code does not contain a copyright notice

#ifndef MY_ROBOT_INTERFACES__SRV__DETAIL__RESET_ROBOT__STRUCT_H_
#define MY_ROBOT_INTERFACES__SRV__DETAIL__RESET_ROBOT__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in srv/ResetRobot in the package my_robot_interfaces.
typedef struct my_robot_interfaces__srv__ResetRobot_Request
{
  /// if true stop the robot what we send the robot
  bool force_stop;
} my_robot_interfaces__srv__ResetRobot_Request;

// Struct for a sequence of my_robot_interfaces__srv__ResetRobot_Request.
typedef struct my_robot_interfaces__srv__ResetRobot_Request__Sequence
{
  my_robot_interfaces__srv__ResetRobot_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} my_robot_interfaces__srv__ResetRobot_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'status'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/ResetRobot in the package my_robot_interfaces.
typedef struct my_robot_interfaces__srv__ResetRobot_Response
{
  /// if true robot reset successfully what the robot sends back
  bool success;
  /// status of the robot what the robot sends back
  rosidl_runtime_c__String status;
} my_robot_interfaces__srv__ResetRobot_Response;

// Struct for a sequence of my_robot_interfaces__srv__ResetRobot_Response.
typedef struct my_robot_interfaces__srv__ResetRobot_Response__Sequence
{
  my_robot_interfaces__srv__ResetRobot_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} my_robot_interfaces__srv__ResetRobot_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // MY_ROBOT_INTERFACES__SRV__DETAIL__RESET_ROBOT__STRUCT_H_
