import sys
from PyQt6.QtWidgets import QApplication
from Ext import MainWindowExt

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindowExt()
    w.show()
    sys.exit(app.exec())
