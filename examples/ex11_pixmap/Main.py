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

        pixmap = QPixmap('images/setting.png')   # QPixmap 객체 생성
        if pixmap.isNull():                      # 파일을 못 읽었는지 확인
            print('그림 파일을 찾을 수 없습니다.')
        print('그림 크기 :', pixmap.size())

        # (1) Label을 그림 크기에 맞춘다
        self.label_3.setFrameShape(QFrame.Box)       # 크기 확인용 외곽선
        self.label_3.setPixmap(pixmap)
        self.label_3.resize(pixmap.size())

        # (2) scaledContents = False : 그림은 원래 크기 그대로
        self.label.setFrameShape(QFrame.Box)
        self.label.setPixmap(pixmap)

        # (3) scaledContents = True : 그림을 Label 크기에 맞게 늘린다
        self.label_2.setFrameShape(QFrame.Box)
        self.label_2.setPixmap(pixmap)
        self.label_2.setScaledContents(True)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
