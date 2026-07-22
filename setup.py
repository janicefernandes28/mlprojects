from setuptools import find_packages ,setup

from typing import List
def get_requirements(file_path:str)->List[str]:

    '''This function returns
     the list of requirements'''

    requirements=[]
    with open(file_path) as fileobj:
        list1 = fileobj.readlines() 
        print(list1)





setup(
name='mlproject',
version='0.0.1',
author='janice',
author_email='janice.samaira@gmail.com',
Packages=find_packages,
Install_requires=get_requirements('requirements.txt')
#Install_requires=['pandas','numpy','seaborn']
)
