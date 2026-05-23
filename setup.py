from setuptools import setup, find_packages

setup(
    name="netscope",
    version="0.1.0",
    description="Terminal network monitoring suite. Real-time bandwidth, connections, ping heatmap.",
    author="hiimhermes-self",
    url="https://github.com/hiimhermes-self/netscope",
    packages=find_packages(),
    python_requires=">=3.10",
    entry_points={
        "console_scripts": [
            "netscope=netscope.__main__:main",
        ],
    },
    extras_require={
        "dev": ["pytest>=7.0", "pytest-cov>=4.0"],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3",
    ],
)
