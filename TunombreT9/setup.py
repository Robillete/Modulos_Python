"""
Script de configuración para el paquete TunombreT9
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="RubenLopezperezT9",
    version="1.0.0",
    author="Rubén López Pérez",
    author_email="rubenlp2003@gmail.com",
    description="Módulo de utilidades para procesamiento de cadenas y conversiones",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/rubenlopezperez/RubenLopezperezT9",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.7",
    keywords="cadenas conversiones procesamiento",
    project_urls={
        "Bug Reports": "https://github.com/rubenlopezperez/RubenLopezperezT9/issues",
        "Source": "https://github.com/rubenlopezperez/RubenLopezperezT9",
    },
)
