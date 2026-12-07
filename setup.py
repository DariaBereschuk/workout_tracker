from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="workout_tracker",
    version="0.1.0",
    author="Берещук Дарья",
    author_email=" ",
    description="Пакет для учета тренировок и отслеживания прогресса",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/DariaBereschuk/workout_tracker.git",
    packages=find_packages("."),
    scripts=["bin/workout_tracker"],
    python_requires=">=3.8",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
