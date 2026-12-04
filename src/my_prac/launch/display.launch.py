import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    ld= LaunchDescription()

    urdf_file_path = '/home/ubuntu/ros_pr/src/my_prac/urdf/robo.urdf'

    ##ye genral method h jo use hota h
    """package_name='my_prac'
    pkg_path=get_package_share_directory(package_name)

    urdf_file_relative_path='urdf/robo.urdf'
    rviz_config_path = os.path.join(pkg_path, 'rviz/urdf_config.rviz')

    urdf_file_path=os.path.join(pkg_path,urdf_file_relative_path)"""

    with open(urdf_file_path,'r') as infp:
        robot_desc=infp.read()

    # NODE 1: Robot State Publisher
    robot_state_publisher_node=Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[
            {'robot_description':robot_desc}
        ]
    )

    # NODE 2: Joint State Publisher GUI
    joint_state_publisher_gui_node=Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        output='screen'
    )

    # NODE 3: RViz2
    rviz_node=Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['--fixed-frame', 'base_link'],   ##phele eka question hota h fr uska answer hota h
        output='screen'
    )


    ##gazebo on karne ka code ye koi node nahi h
    gazebo_share = get_package_share_directory('gazebo_ros')
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gazebo_share, 'launch', 'gazebo.launch.py')
        )
    )

    ##spawn wala node
    spawn_robot_node = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic', 'robot_description', '-entity', 'prac_robo', '-z', '0.5'],
        output='screen'
    )

    ld.add_action(robot_state_publisher_node)
    ld.add_action(joint_state_publisher_gui_node)
    ld.add_action(rviz_node)
    ld.add_action(gazebo_launch) 
    ld.add_action(spawn_robot_node)

    return ld