from setuptools import setup, find_packages

setup(
    name="password-crypt-mcp",
    version="0.1.0",
    description="MCP server for password encryption with multiple algorithms",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "fastmcp>=3.2.0",
        "bcrypt>=4.0.0",
        "passlib>=1.7.4",
        "cryptography>=41.0.0",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "password-crypt-mcp=main:main",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
)
