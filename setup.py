from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="azure-synapse-fincrime-demo",
    version="1.0.0",
    author="Financial Crime Analysis Team",
    author_email="fincrime-team@example.com",
    description="AZURE Financial Crime Analysis Demonstration",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/azure-synapse-fincrime-demo",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": ["pytest", "black", "flake8", "mypy", "pre-commit"],
        "ml": ["scikit-learn", "tensorflow", "torch"],
        "viz": ["plotly", "bokeh", "dash"],
    },
    entry_points={
        "console_scripts": [
            "azure-synapse-fincrime-demo=src.main.app:main",
        ],
    },
)
