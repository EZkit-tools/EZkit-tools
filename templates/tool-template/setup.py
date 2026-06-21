"""EZkit tool packaging template."""
from setuptools import setup, find_packages

setup(
    name="ezkit-{TOOLNAME}",
    version="0.1.0",
    author="EZ",
    author_email="ez@ezkittools.com",
    description="One-line description",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/EZkit-tools/ezkit-{TOOLNAME}",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        # Add dependencies here
    ],
    entry_points={
        "console_scripts": [
            "ezkit-{TOOLNAME}=ezkit_{TOOLNAME}.cli:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Security",
        "Intended Audience :: Information Technology",
        "Development Status :: 3 - Alpha",
    ],
    keywords="security pentest recon offensive",
    project_urls={
        "Bug Reports": "https://github.com/EZkit-tools/ezkit-{TOOLNAME}/issues",
        "Source": "https://github.com/EZkit-tools/ezkit-{TOOLNAME}",
        "EZkit": "https://github.com/EZkit-tools",
    },
)
