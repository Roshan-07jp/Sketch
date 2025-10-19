# Artify Studio

![Artify Studio Logo](assets/images/logo.png)

> **Advanced Python-based image transformation app**

Artify Studio is a powerful desktop application that transforms your images into stunning artistic creations. Whether you want to convert photos into pencil sketches, colored sketches, or generate turtle graphics, Artify Studio provides an intuitive interface and professional-grade tools for all your artistic needs.

## ✨ Features

### 🎨 Image Transformation
- **Pencil Sketch**: Convert images to realistic pencil drawings
- **Colored Sketch**: Transform images into vibrant colored sketches
- **Turtle Graphics**: Generate artistic patterns using turtle graphics algorithms

### 🖥️ User Interface
- Modern, intuitive PyQt5-based GUI
- Drag-and-drop image import
- Real-time preview of transformations
- Customizable output settings
- Batch processing capabilities

### 🔧 Advanced Tools
- Multiple sketch styles and intensities
- Color palette customization
- Resolution and quality controls
- Export in various formats (PNG, JPEG, SVG)

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Install from PyPI (Recommended)
```bash
pip install artify-studio
```

### Install from Source
```bash
git clone https://github.com/roshan/artify-studio.git
cd artify-studio
pip install -r requirements.txt
python setup.py install
```

### Run the Application
#### Command Line
```bash
artify-studio
```

#### GUI Mode
```bash
artify-studio-gui
```

## 📖 Usage

1. **Launch Artify Studio**
   ```bash
   artify-studio-gui
   ```

2. **Import Image**
   - Click "Open Image" or drag and drop your image
   - Supported formats: PNG, JPEG, JPG, BMP, TIFF

3. **Choose Transformation**
   - Select from Pencil Sketch, Colored Sketch, or Turtle Graphics
   - Adjust parameters using the control panel

4. **Customize Settings**
   - Modify intensity, colors, and output resolution
   - Preview changes in real-time

5. **Export Result**
   - Choose output format and quality
   - Save to your desired location

### Command Line Usage
```bash
# Basic usage
artify-studio input.jpg --output result.png --style pencil

# Advanced options
artify-studio input.jpg --output result.png --style colored --intensity 0.8 --resolution 1920x1080
```

## 📸 Screenshots

*Add screenshots here*

## 🛠️ Development

### Setup Development Environment
```bash
git clone https://github.com/roshan/artify-studio.git
cd artify-studio
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Run Tests
```bash
python -m pytest tests/
```

### Code Formatting
```bash
black artify_studio/
flake8 artify_studio/
```

## 📁 Project Structure

```
artify-studio/
├── artify_studio/          # Main package
│   ├── converters/         # Image transformation modules
│   ├── ui/                # GUI components
│   ├── utils/             # Utility functions
│   └── main.py            # Application entry point
├── assets/                # Static assets (icons, styles)
├── config/                # Configuration files
├── docs/                  # Documentation
├── tests/                 # Test suite
├── output/                # Default output directory
├── requirements.txt       # Python dependencies
├── setup.py              # Package configuration
└── README.md             # This file
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 style guidelines
- Write tests for new features
- Update documentation as needed
- Ensure all tests pass before submitting PR

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [PyQt5](https://www.riverbankcomputing.com/software/pyqt/) for the GUI
- Image processing powered by [OpenCV](https://opencv.org/) and [Pillow](https://python-pillow.org/)
- Sketch algorithms inspired by traditional art techniques

## 📞 Support

If you encounter any issues or have questions:

- 📧 Email: support@artifystudio.com
- 🐛 [Bug Reports](https://github.com/roshan/artify-studio/issues)
- 💬 [Discussions](https://github.com/roshan/artify-studio/discussions)
- 📖 [Documentation](https://docs.artifystudio.com)

## 🗺️ Roadmap

- [ ] Mobile app version
- [ ] Plugin system for custom effects
- [ ] AI-powered style transfer
- [ ] Cloud processing capabilities
- [ ] Video transformation support

---

**Made with ❤️ by [Roshan](https://github.com/roshan)**
