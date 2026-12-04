from setuptools import find_packages, setup

package_name = 'my_robot_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='arpit-yadav',
    maintainer_email='arpit-yadav@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "test_node = my_robot_controller.my_first_node:main",
            "spin=my_robot_controller.draw_circle_pub:main",
            "life=my_robot_controller.pose_sub:main",
            "turtle_controller=my_robot_controller.turtle_controller:main"
        ],
    },
)
