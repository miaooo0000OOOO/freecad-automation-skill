from setuptools import setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="freecad-automation",
    version="2.0.0",
    author="",
    description="FreeCAD automation toolkit — macro scripts and MCP tool integration",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering",
    ],
    keywords="freecad automation cad mcp macro",
    python_requires=">=3.10",
)
