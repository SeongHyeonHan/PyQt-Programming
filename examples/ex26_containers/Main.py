import sys, subprocess
from PyQt5.QtCore import Qt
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

        # (3) Stacked Widget : 스스로는 페이지를 바꾸는 장치가 없다
        self.listWidget.addItems(['학년', '성별'])
        self.stackedWidget.setFrameShape(QFrame.StyledPanel)
        # 목록에서 고른 줄 번호(0, 1)를 Stacked Widget 의 페이지 번호로 쓴다
        self.listWidget.currentRowChanged.connect(self.stackedWidget.setCurrentIndex)
        self.listWidget.setCurrentRow(0)

        # (4) Scroll Area : 안의 widget 이 더 크면 스크롤 바가 생긴다
        self.lblBig.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.lblBig.setStyleSheet('background-color: lightsteelblue;')

        # (6) Frame : 제목 없이 테두리만 있는 상자
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)

        # 페이지가 바뀔 때 나오는 시그널
        self.toolBox.currentChanged.connect(self.page_changed)
        self.tabWidget.currentChanged.connect(self.page_changed)
        self.stackedWidget.currentChanged.connect(self.page_changed)

    def page_changed(self, index):
        print('현재 페이지 번호 :', index)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
