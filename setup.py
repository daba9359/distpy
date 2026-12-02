#!/usr/bin/env python
"""
File: setup.py
Author: Keith Tauscher
Date: 12 Aug 2017

Description: Installs distpy.
"""

from setuptools import setup, find_packages

setup(
    name='distpy',
    version='0.1',
    description='Distributions in Python',

    packages=find_packages(
        include=['distpy', 'distpy.*']
    ),

    install_requires=[
        'numpy>=2.0,<2.4',
        'scipy>=1.15,<1.16',
        'matplotlib',
        'h5py',
        'healpy',
        'multiprocess',
    ],
)

