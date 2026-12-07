from setuptools import find_packages, setup

package_name = 'aisd_speaking'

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
    maintainer='aisd',
    maintainer_email='khou0117@algonquinlive.com',
    description='Speaks text out loud using google text to service when the speak service is called',
    license='no license',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'speak = aisd_speaking.speak:main',
        ],
    },

)
