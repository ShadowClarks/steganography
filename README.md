# Steganography Tool

A Python-based desktop application for hiding and extracting secret text within images using the Least Significant Bit (LSB) technique. Built during an internship project, this tool features a clean GUI for easy interaction and automation.

## ✨ Features

- 🔐 **Embed Messages**: Hide secret text within images.
- 🔎 **Extract Messages**: Retrieve hidden text from steganographically altered images.
- 🖼️ **Image Support**: Compatible with PNG, BMP, and JPEG formats.
- 🖥️ **Graphical Interface**: Built with PyQt6 for user-friendly experience.
- 💾 **Auto-Save**: Saves embedded images in the `embedded_images/` folder.

## 📦 Prerequisites

- Python 3.x  
- [Pillow](https://pypi.org/project/Pillow/)  
- [PyQt6](https://pypi.org/project/PyQt6/)

## 🛠 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/ShadowClarks/steganography.git
   cd steganography
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

Run the application:
```bash
python main.py
```

### GUI Instructions:
- **Select Image** → Choose an image.
- **Embed Message** → Type your secret text and click *Embed*. Output saved in `embedded_images/`.
- **Extract** → Select a modified image to retrieve the hidden message.

## 📁 Project Structure

```
steganography/
├── assets/
│   ├── icons/
│   └── images/
├── embedded_images/
├── gui.py
├── main.py
├── steganography_logic.py
├── reports/
├── requirements.txt
└── .gitignore
```

## 📄 .gitignore (Important)

```gitignore
__pycache__/
*.pyc
.vscode/
.idea/
.DS_Store
venv/
env/
embedded_images/
```

## ✅ Deployment on GitHub

1. Create a new GitHub repository (without README or .gitignore).
2. Initialize Git:
   ```bash
   git init
   ```
3. Add `.gitignore` and `requirements.txt`.
4. Stage and commit:
   ```bash
   git add .
   git commit -m "Initial commit"
   ```
5. Link and push:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/steganography.git
   git push -u origin main
   ```

---
