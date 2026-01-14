import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'my_robot_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share',package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.xacro')),
        (os.path.join('share', package_name, 'config'), glob('config/*')),
        (os.path.join('share', package_name, 'rviz'), glob('rviz/*.rviz')),
        (os.path.join('share',package_name, 'maps'), glob('maps/*')),


    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='raj',
    maintainer_email='raj@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "robot_node = my_robot_pkg.robot_node:main",
            "robot_node_2 = my_robot_pkg.robot_node_2:main",
            "robot_node_3 = my_robot_pkg.robot_node_3:main",
            "action_server = my_robot_pkg.action_server:main",
            "action_client = my_robot_pkg.action_client:main",
            "frame_listener = my_robot_pkg.frame_listener:main",
            "camera_node = my_robot_pkg.camera_node:main",
            "fusion_node = my_robot_pkg.fusion_node:main",
            "obstacle_avoidance = my_robot_pkg.obstacle_avoidance:main",
            "obstacle_avoidance_service = my_robot_pkg.obstacle_avoidance_service:main",
            "lifecycle_turn = my_robot_pkg.lifecycle_turn:main",
            "patrol = my_robot_pkg.patrol:main",
            "security = my_robot_pkg.security:main",
            "emergy_stop = my_robot_pkg.emergy_stop:main",
            "warehouse_worker = my_robot_pkg.warehouseworker:main",
            "multi_threaded_node = my_robot_pkg.multithreading:main",
        ],
    },
)
