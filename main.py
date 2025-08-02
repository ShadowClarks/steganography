import sys
from PyQt6.QtWidgets import QApplication
from gui import SteganographyGUI

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SteganographyGUI()
    window.show()
    sys.exit(app.exec())