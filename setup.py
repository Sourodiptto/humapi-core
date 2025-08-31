from setuptools import setup, find_packages
from pathlib import Path

about = {}
with open("humapi/version.py", encoding="utf-8") as f:
    exec(f.read(), about)

setup(
    name="humapi",
    version=about["__version__"],
    description="HumAPI – Human Friendly APIs via CLI",
    long_description=Path("README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    author="Souro",
    author_email="you@example.com",
    url="https://github.com/Sourodiptto/humapi-core",
    license="MIT",
    packages=find_packages(exclude=("tests", "docs")),
    install_requires=[
        "click>=8.0",
        "requests>=2.25",
        "rich>=13.0",
        "openai>=1.0.0",
    ],
    entry_points={"console_scripts": ["humapi=humapi.cli:main"]},
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
)

