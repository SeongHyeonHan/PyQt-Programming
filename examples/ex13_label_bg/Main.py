import sys, subprocess
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import *

import res_rc      # ':/icon/...' 경로를 쓰기 위해 필요하다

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

        # (1) image : 글자(캡션)와 그림을 함께 표시
        self.lblImage.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.lblImage.setStyleSheet(
            'image: url(:/icon/images/setting.png);'
            'image-position: left;')

        # (2) border-image : 크기가 바뀌어도 외곽에 맞춰지는 그림
        self.lblBorder.setAlignment(Qt.AlignCenter)
        self.lblBorder.setStyleSheet(
            'border-image: url(:/icon/images/border.png);')

        # (3) background-image : 타일처럼 반복해서 깔리는 배경
        self.lblBack.setText('background\nimage')
        self.lblBack.setAlignment(Qt.AlignCenter)
        self.lblBack.setStyleSheet(
            'background-image: url(:/icon/images/pattern.png);'
            'font: bold 14pt;')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
