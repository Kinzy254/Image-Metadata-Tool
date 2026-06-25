"""
Standard Distribution and Packaging Script.
Configures package discovery, binary entry points, and strict core dependency limits.
"""
from setuptools import setup, find_packages

setup(
    name="image_metadata_tool",
    version="1.0.0",
    author="Charles Kinzi",
    author_init="https://github.com/Kinzy254",
    description="Image Metadata Extraction and Structural Analysis Pipeline",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/Kinzy254/Image-Metadata-Tool",
    packages=find_packages(exclude=["tests*", "docs*", "examples*"]),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.12",
        "Topic :: Multimedia :: Graphics",
        "Topic :: Scientific/Engineering :: Image Processing",
    ],
    python_requires=">=3.12",
    install_requires=[
        "numpy>=1.26.0",
        "opencv-python>=4.9.0.80",
        "Pillow>=10.2.0",
        "imagehash>=4.3.1",
        "scipy>=1.12.0",
        "pywin32>=308"
    ],
    entry_points={
        "console_scripts": [
            "image-meta=image_metadata_tool.cli:main",
        ],
    },
)