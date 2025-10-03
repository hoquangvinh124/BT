import asyncio
from PyQt6.QtWidgets import QMainWindow, QMessageBox
from Flop_qua_thi_ghi_ten_anh_vao import Ui_mainWindow
from Translate import translate_text, retrieve_languages


class MainWindowExt(QMainWindow, Ui_mainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)  

        self.comboBox.addItems(retrieve_languages())
        self.pushButton.clicked.connect(self.perform_translation)

    def perform_translation(self):
        source_text = self.line_source.text()
        target_language = self.comboBox.currentText()
        try:
            translated_text = asyncio.run(translate_text(source_text, target_language))
            self.lineEdit_2.setText(translated_text)
        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Đã xảy ra lỗi khi dịch: {e}")

      