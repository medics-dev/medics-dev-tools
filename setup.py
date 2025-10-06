"""
Setup configuration for medics-dev-tools package.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

# Read version from version.py
version_info = {}
with open(this_directory / "medics_dev_tools" / "version.py", encoding='utf-8') as f:
    exec(f.read(), version_info)

setup(
    name="medics-dev-tools",
    version=version_info['__version__'],
    author=version_info['__author__'],
    author_email="medics-dev@example.com",
    description=version_info['__description__'],
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/medics-dev/medics-dev-tools",
    project_urls={
        "Bug Tracker": "https://github.com/medics-dev/medics-dev-tools/issues",
        "Documentation": "https://github.com/medics-dev/medics-dev-tools/wiki",
        "Source Code": "https://github.com/medics-dev/medics-dev-tools",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Software Development :: Testing :: Mocking",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "PySide6>=6.5.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "pylint>=2.17.0",
        ],
    },
    keywords="medics extension development testing mock",
    license=version_info['__license__'],
)
