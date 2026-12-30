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

        self.btnOpen.clicked.connect(self.openImage)

    def openImage(self):
        show_filter = ("모든 파일(*.*);;비트맵 파일(*.bmp);;JPEG(*.jpg *.jpeg);;"
                       "GIF(*.gif);;PNG(*.png);;ICO(*.ico)")
        init_filter = "JPEG(*.jpg *.jpeg)"
        file_info = QFileDialog.getOpenFileName(
            self, '그림 열기', '', show_filter, init_filter)
        if not file_info[0]:                 # 취소를 누른 경우
            return

        pixmap = QPixmap(file_info[0])
        if pixmap.isNull():                  # 그림 파일이 아닌 경우
            QMessageBox.warning(self, '이미지뷰어', '그림 파일이 아닙니다.')
            return

        self.lblImage.setPixmap(pixmap)
        self.lblImage.resize(pixmap.size())
        file_name = file_info[0].split('/')[-1]
        self.setWindowTitle('이미지뷰어 : ' + file_name)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
