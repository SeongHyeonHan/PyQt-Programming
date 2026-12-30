import sys, subprocess
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import *

import res_rc      # pyrcc5 로 만든 리소스 모듈. import 만 해도 등록된다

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

        # 리소스 파일 안의 그림은 경로가 ':/' 로 시작한다
        pixmap = QPixmap(':/icon/images/setting.png')

        self.label_2.setPixmap(pixmap)
        self.label_2.resize(pixmap.size())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
