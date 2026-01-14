// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from my_robot_interfaces:srv/ResetRobot.idl
// generated code does not contain a copyright notice

#ifndef MY_ROBOT_INTERFACES__SRV__DETAIL__RESET_ROBOT__BUILDER_HPP_
#define MY_ROBOT_INTERFACES__SRV__DETAIL__RESET_ROBOT__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "my_robot_interfaces/srv/detail/reset_robot__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace my_robot_interfaces
{

namespace srv
{

namespace builder
{

class Init_ResetRobot_Request_force_stop
{
public:
  Init_ResetRobot_Request_force_stop()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::my_robot_interfaces::srv::ResetRobot_Request force_stop(::my_robot_interfaces::srv::ResetRobot_Request::_force_stop_type arg)
  {
    msg_.force_stop = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::srv::ResetRobot_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::srv::ResetRobot_Request>()
{
  return my_robot_interfaces::srv::builder::Init_ResetRobot_Request_force_stop();
}

}  // namespace my_robot_interfaces


namespace my_robot_interfaces
{

namespace srv
{

namespace builder
{

class Init_ResetRobot_Response_status
{
public:
  explicit Init_ResetRobot_Response_status(::my_robot_interfaces::srv::ResetRobot_Response & msg)
  : msg_(msg)
  {}
  ::my_robot_interfaces::srv::ResetRobot_Response status(::my_robot_interfaces::srv::ResetRobot_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::srv::ResetRobot_Response msg_;
};

class Init_ResetRobot_Response_success
{
public:
  Init_ResetRobot_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ResetRobot_Response_status success(::my_robot_interfaces::srv::ResetRobot_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_ResetRobot_Response_status(msg_);
  }

private:
  ::my_robot_interfaces::srv::ResetRobot_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::srv::ResetRobot_Response>()
{
  return my_robot_interfaces::srv::builder::Init_ResetRobot_Response_success();
}

}  // namespace my_robot_interfaces

#endif  // MY_ROBOT_INTERFACES__SRV__DETAIL__RESET_ROBOT__BUILDER_HPP_
