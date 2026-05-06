from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="freecad-automation",
    version="1.0.0",
    author="FreeCAD Automation Contributors",
    description="FreeCAD automation toolkit — MCP tool integration for parametric CAD modeling",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/miaooo0000OOOO/freecad-automation-skill",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering",
    ],
    keywords="freecad automation cad mcp parametric",
    python_requires=">=3.10",
)
