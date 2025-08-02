import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
    QTextEdit, QFileDialog, QMessageBox, QGroupBox
)
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import QSize
from steganography_logic import Steganography

class SteganographyGUI(QWidget):
    """
    A GUI for the Steganography tool using PyQt6.
    """
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Steganography Tool")
        self.setWindowIcon(QIcon("assests/icons/app_icon.png"))
        self.setGeometry(100, 100, 600, 400)

        self.steganography = Steganography()
        self.image_path = None

        self.init_ui()

    def init_ui(self):
        """Initializes the user interface."""
        main_layout = QVBoxLayout()

        # File selection section
        file_box = QGroupBox("Image Selection")
        file_layout = QHBoxLayout()
        self.file_label = QLabel("No image selected.")
        self.file_label.setWordWrap(True)
        file_layout.addWidget(self.file_label)
        select_button = QPushButton("Select Image")
        select_button.clicked.connect(self.select_image)
        file_layout.addWidget(select_button)
        file_box.setLayout(file_layout)
        main_layout.addWidget(file_box)

        # Embed message section
        embed_box = QGroupBox("Embed Message")
        embed_layout = QVBoxLayout()
        self.message_input = QTextEdit()
        self.message_input.setPlaceholderText("Enter message to embed...")
        embed_layout.addWidget(self.message_input)
        embed_button = QPushButton("Embed")
        embed_button.clicked.connect(self.embed)
        embed_layout.addWidget(embed_button)
        embed_box.setLayout(embed_layout)
        main_layout.addWidget(embed_box)

        # Extract message section
        extract_box = QGroupBox("Extract Message")
        extract_layout = QVBoxLayout()
        self.extracted_text = QTextEdit()
        self.extracted_text.setReadOnly(True)
        self.extracted_text.setPlaceholderText("Extracted message will appear here...")
        extract_layout.addWidget(self.extracted_text)
        extract_button = QPushButton("Extract")
        extract_button.clicked.connect(self.extract)
        extract_layout.addWidget(extract_button)
        extract_box.setLayout(extract_layout)
        main_layout.addWidget(extract_box)

        self.setLayout(main_layout)

    def select_image(self):
        """Opens a file dialog to select an image."""
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Select an Image",
            "",
            "Image files (*.png *.bmp *.jpg *.jpeg *.gif *.tiff);;All files (*.*)"
        )
        if filename:
            self.image_path = filename
            self.file_label.setText(f"Selected Image: {self.image_path}")

    def embed(self):
        """Handles the embedding process."""
        if not self.image_path:
            QMessageBox.critical(self, "Error", "Please select an image first.")
            return

        message = self.message_input.toPlainText().strip()
        if not message:
            QMessageBox.critical(self, "Error", "Please enter a message to embed.")
            return

        # Define the output directory and create it if it doesn't exist
        output_dir = "embedded_images"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # Get the original filename to create the new one
        original_filename = os.path.basename(self.image_path)
        filename, extension = os.path.splitext(original_filename)
        output_path = os.path.join(output_dir, f"{filename}_embedded{extension}")

        result = self.steganography.embed_message(self.image_path, message, output_path)
        QMessageBox.information(self, "Embedding Result", result)

    def extract(self):
        """Handles the extraction process."""
        if not self.image_path:
            QMessageBox.critical(self, "Error", "Please select an image first.")
            return

        extracted = self.steganography.extract_message(self.image_path)
        self.extracted_text.setPlainText(extracted)