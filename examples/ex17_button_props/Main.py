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

        # 속성 설정 ------------------------------------------------
        self.btnPush.setShortcut('Ctrl+P')          # 단축키
        self.btnDisable.setEnabled(False)           # 동작하지 않는 버튼
        self.btnFlat.setFlat(True)                  # 테두리 없는 버튼
        self.btnCheckable.setCheckable(True)        # toggle 버튼
        self.btnAutoRepeat.setAutoRepeat(True)      # 누르고 있으면 반복
        self.btnDefault.setDefault(True)            # 기본 버튼

        # 각 버튼의 clicked 시그널에 슬롯 연결 ---------------------
        self.btnPush.clicked.connect(self.btnPush_clicked)
        self.btnDisable.clicked.connect(self.btnDisable_clicked)
        self.btnFlat.clicked.connect(self.btnFlat_clicked)
        self.btnCheckable.clicked.connect(self.btnCheckable_clicked)
        self.btnAutoRepeat.clicked.connect(self.btnAutoRepeat_clicked)
        self.btnDefault.clicked.connect(self.btnDefault_clicked)

    def btnPush_clicked(self):
        print("btnPush_clicked")

    def btnDisable_clicked(self):
        print("btnDisable_clicked")

    def btnFlat_clicked(self):
        print("btnFlat_clicked")

    def btnCheckable_clicked(self):
        print("btnCheckable_clicked")

    def btnAutoRepeat_clicked(self):
        print("btnAutoRepeat_clicked")

    def btnDefault_clicked(self):
        print("btnDefault_clicked")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
