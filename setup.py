from setuptools import setup, find_packages

# Read the contents of your README file
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements from requirements.txt
def read_requirements():
    with open("requirements.txt", "r") as req_file:
        return [line.strip() for line in req_file if line.strip() and not line.startswith("#")]

setup(
    name="artify-studio",
    version="1.0.0",
    author="Roshan",
    author_email="roshan@example.com",
    description="Advanced Python-based image transformation app",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/roshan/artify-studio",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Multimedia :: Graphics :: Presentation",
        "Topic :: Multimedia :: Graphics :: Viewers",
    ],
    python_requires=">=3.7",
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": [
            "artify-studio=artify_studio.main:main",
        ],
        "gui_scripts": [
            "artify-studio-gui=artify_studio.main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "artify_studio": [
            "assets/**/*",
            "config/**/*",
            "docs/**/*",
        ],
    },
    keywords=[
        "image processing",
        "art",
        "sketch",
        "drawing",
        "pencil sketch",
        "colored sketch",
        "turtle graphics",
        "PyQt5",
        "opencv",
        "python",
    ],
    project_urls={
        "Bug Reports": "https://github.com/roshan/artify-studio/issues",
        "Source": "https://github.com/roshan/artify-studio",
        "Documentation": "https://github.com/roshan/artify-studio/blob/main/README.md",
    },
)