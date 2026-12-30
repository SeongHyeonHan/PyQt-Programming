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

        # 버튼의 세로 sizePolicy 는 기본이 Fixed 이므로 Expanding 으로 바꾼다
        self.btnPush1.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Expanding)
        self.btnPush2.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Expanding)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
