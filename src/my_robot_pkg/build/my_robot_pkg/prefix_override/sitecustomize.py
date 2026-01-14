import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/raj/raj_prac_ws/src/my_robot_pkg/install/my_robot_pkg'
