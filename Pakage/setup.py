from setuptools import setup,find_packages

setup(
    name='Assestent-stt',
    version='0.1',
    author='Aditya',
    author_email='sureshaddi854@gmail.com',
    description='This is speech to text created by Aditya '
)
packages = find_packages(),
install_requirement = [
    'selenium',
    'webdriver_manager'
]
