// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from my_robot_interfaces:action/MapsRobot.idl
// generated code does not contain a copyright notice

#ifndef MY_ROBOT_INTERFACES__ACTION__DETAIL__MAPS_ROBOT__BUILDER_HPP_
#define MY_ROBOT_INTERFACES__ACTION__DETAIL__MAPS_ROBOT__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "my_robot_interfaces/action/detail/maps_robot__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace my_robot_interfaces
{

namespace action
{

namespace builder
{

class Init_MapsRobot_Goal_target_y
{
public:
  explicit Init_MapsRobot_Goal_target_y(::my_robot_interfaces::action::MapsRobot_Goal & msg)
  : msg_(msg)
  {}
  ::my_robot_interfaces::action::MapsRobot_Goal target_y(::my_robot_interfaces::action::MapsRobot_Goal::_target_y_type arg)
  {
    msg_.target_y = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_Goal msg_;
};

class Init_MapsRobot_Goal_target_x
{
public:
  Init_MapsRobot_Goal_target_x()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MapsRobot_Goal_target_y target_x(::my_robot_interfaces::action::MapsRobot_Goal::_target_x_type arg)
  {
    msg_.target_x = std::move(arg);
    return Init_MapsRobot_Goal_target_y(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_Goal msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::action::MapsRobot_Goal>()
{
  return my_robot_interfaces::action::builder::Init_MapsRobot_Goal_target_x();
}

}  // namespace my_robot_interfaces


namespace my_robot_interfaces
{

namespace action
{

namespace builder
{

class Init_MapsRobot_Result_distance_traveled
{
public:
  Init_MapsRobot_Result_distance_traveled()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::my_robot_interfaces::action::MapsRobot_Result distance_traveled(::my_robot_interfaces::action::MapsRobot_Result::_distance_traveled_type arg)
  {
    msg_.distance_traveled = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_Result msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::action::MapsRobot_Result>()
{
  return my_robot_interfaces::action::builder::Init_MapsRobot_Result_distance_traveled();
}

}  // namespace my_robot_interfaces


namespace my_robot_interfaces
{

namespace action
{

namespace builder
{

class Init_MapsRobot_Feedback_current_distance_to_target
{
public:
  Init_MapsRobot_Feedback_current_distance_to_target()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::my_robot_interfaces::action::MapsRobot_Feedback current_distance_to_target(::my_robot_interfaces::action::MapsRobot_Feedback::_current_distance_to_target_type arg)
  {
    msg_.current_distance_to_target = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_Feedback msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::action::MapsRobot_Feedback>()
{
  return my_robot_interfaces::action::builder::Init_MapsRobot_Feedback_current_distance_to_target();
}

}  // namespace my_robot_interfaces


namespace my_robot_interfaces
{

namespace action
{

namespace builder
{

class Init_MapsRobot_SendGoal_Request_goal
{
public:
  explicit Init_MapsRobot_SendGoal_Request_goal(::my_robot_interfaces::action::MapsRobot_SendGoal_Request & msg)
  : msg_(msg)
  {}
  ::my_robot_interfaces::action::MapsRobot_SendGoal_Request goal(::my_robot_interfaces::action::MapsRobot_SendGoal_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_SendGoal_Request msg_;
};

class Init_MapsRobot_SendGoal_Request_goal_id
{
public:
  Init_MapsRobot_SendGoal_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MapsRobot_SendGoal_Request_goal goal_id(::my_robot_interfaces::action::MapsRobot_SendGoal_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_MapsRobot_SendGoal_Request_goal(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_SendGoal_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::action::MapsRobot_SendGoal_Request>()
{
  return my_robot_interfaces::action::builder::Init_MapsRobot_SendGoal_Request_goal_id();
}

}  // namespace my_robot_interfaces


namespace my_robot_interfaces
{

namespace action
{

namespace builder
{

class Init_MapsRobot_SendGoal_Response_stamp
{
public:
  explicit Init_MapsRobot_SendGoal_Response_stamp(::my_robot_interfaces::action::MapsRobot_SendGoal_Response & msg)
  : msg_(msg)
  {}
  ::my_robot_interfaces::action::MapsRobot_SendGoal_Response stamp(::my_robot_interfaces::action::MapsRobot_SendGoal_Response::_stamp_type arg)
  {
    msg_.stamp = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_SendGoal_Response msg_;
};

class Init_MapsRobot_SendGoal_Response_accepted
{
public:
  Init_MapsRobot_SendGoal_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MapsRobot_SendGoal_Response_stamp accepted(::my_robot_interfaces::action::MapsRobot_SendGoal_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_MapsRobot_SendGoal_Response_stamp(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_SendGoal_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::action::MapsRobot_SendGoal_Response>()
{
  return my_robot_interfaces::action::builder::Init_MapsRobot_SendGoal_Response_accepted();
}

}  // namespace my_robot_interfaces


namespace my_robot_interfaces
{

namespace action
{

namespace builder
{

class Init_MapsRobot_GetResult_Request_goal_id
{
public:
  Init_MapsRobot_GetResult_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::my_robot_interfaces::action::MapsRobot_GetResult_Request goal_id(::my_robot_interfaces::action::MapsRobot_GetResult_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_GetResult_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::action::MapsRobot_GetResult_Request>()
{
  return my_robot_interfaces::action::builder::Init_MapsRobot_GetResult_Request_goal_id();
}

}  // namespace my_robot_interfaces


namespace my_robot_interfaces
{

namespace action
{

namespace builder
{

class Init_MapsRobot_GetResult_Response_result
{
public:
  explicit Init_MapsRobot_GetResult_Response_result(::my_robot_interfaces::action::MapsRobot_GetResult_Response & msg)
  : msg_(msg)
  {}
  ::my_robot_interfaces::action::MapsRobot_GetResult_Response result(::my_robot_interfaces::action::MapsRobot_GetResult_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_GetResult_Response msg_;
};

class Init_MapsRobot_GetResult_Response_status
{
public:
  Init_MapsRobot_GetResult_Response_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MapsRobot_GetResult_Response_result status(::my_robot_interfaces::action::MapsRobot_GetResult_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return Init_MapsRobot_GetResult_Response_result(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_GetResult_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::action::MapsRobot_GetResult_Response>()
{
  return my_robot_interfaces::action::builder::Init_MapsRobot_GetResult_Response_status();
}

}  // namespace my_robot_interfaces


namespace my_robot_interfaces
{

namespace action
{

namespace builder
{

class Init_MapsRobot_FeedbackMessage_feedback
{
public:
  explicit Init_MapsRobot_FeedbackMessage_feedback(::my_robot_interfaces::action::MapsRobot_FeedbackMessage & msg)
  : msg_(msg)
  {}
  ::my_robot_interfaces::action::MapsRobot_FeedbackMessage feedback(::my_robot_interfaces::action::MapsRobot_FeedbackMessage::_feedback_type arg)
  {
    msg_.feedback = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_FeedbackMessage msg_;
};

class Init_MapsRobot_FeedbackMessage_goal_id
{
public:
  Init_MapsRobot_FeedbackMessage_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MapsRobot_FeedbackMessage_feedback goal_id(::my_robot_interfaces::action::MapsRobot_FeedbackMessage::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_MapsRobot_FeedbackMessage_feedback(msg_);
  }

private:
  ::my_robot_interfaces::action::MapsRobot_FeedbackMessage msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::action::MapsRobot_FeedbackMessage>()
{
  return my_robot_interfaces::action::builder::Init_MapsRobot_FeedbackMessage_goal_id();
}

}  // namespace my_robot_interfaces

#endif  // MY_ROBOT_INTERFACES__ACTION__DETAIL__MAPS_ROBOT__BUILDER_HPP_
