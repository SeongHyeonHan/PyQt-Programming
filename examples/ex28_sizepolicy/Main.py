import sys, subprocess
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

        # 윗줄 : 가로 sizePolicy 가 서로 다른 버튼 3개
        self.btnFixed.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.btnMinimum.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        self.btnExpanding.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        # 아랫줄 : 세로 sizePolicy 를 Expanding 으로 바꾼 버튼
        self.btnTall.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        print('sizeHint        :', self.btnFixed.sizeHint())
        print('minimumSizeHint :', self.btnFixed.minimumSizeHint())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
