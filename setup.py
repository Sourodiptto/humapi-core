from setuptools import setup, find_packages

setup(
    name="humapi",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "click",
        "requests"
    ],
    entry_points={
        "console_scripts": [
            "humapi=humapi.cli:main",
        ],
    },
)

