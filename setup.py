from setuptools import setup, find_packages

setup(
    name="guitar_pedal_simulator",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        'numpy',
        'soundfile',
    ],
)
