import sys, subprocess
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import *

GUI_FILE_NAME = 'gui'
subprocess.run([
    sys.executable,
    '-m', 'PyQt5.uic.pyuic',
    '-x', f'{GUI_FILE_NAME}.ui',
    '-o', f'{GUI_FILE_NAME}.py'
])
from gui import Ui_MainWindow


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        pixmap = QPixmap('images/setting.png')     # 원본 64 x 64

        self.lbl1.setPixmap(pixmap.scaled(120, 60))     # 비율 무시하고 120 x 60
        self.lbl2.setPixmap(pixmap.scaledToWidth(100))  # 가로 100, 세로는 비율대로
        self.lbl3.setPixmap(pixmap.scaledToHeight(32))  # 세로 32, 가로는 비율대로


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
