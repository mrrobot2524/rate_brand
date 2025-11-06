from setuptools import setup, find_packages

setup(
    name="brand-rating-analyzer",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "tabulate>=0.9.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
        ]
    },
    python_requires=">=3.8",
)
