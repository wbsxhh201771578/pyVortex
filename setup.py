from setuptools import setup, find_packages

setup(
    name="pyVortex",
    version="2.11.2",
    packages=find_packages(),
    install_requires=[
        "pandas>=2.1.0",
        "numpy>=1.26.0",
        "matplotlib>=3.8.0",
    ],
)
