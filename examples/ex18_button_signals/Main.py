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

        self.btnPush.setShortcut('Ctrl+P')
        self.btnCheckable.setCheckable(True)

        # 일반 버튼의 시그널 4가지
        self.btnPush.pressed.connect(self.btnPush_Pressed)
        self.btnPush.released.connect(self.btnPush_Released)
        self.btnPush.toggled.connect(self.btnPush_Toggled)
        self.btnPush.clicked.connect(self.btnPush_Clicked)

        # checkable 버튼의 시그널 2가지
        self.btnCheckable.clicked.connect(self.btnCheckable_clicked)
        self.btnCheckable.toggled.connect(self.btnCheckable_Toggled)

    def btnPush_Pressed(self):
        print("btnPush_Pressed")

    def btnPush_Released(self):
        print("btnPush_Released")

    def btnPush_Toggled(self):
        print("btnPush_Toggled")

    def btnPush_Clicked(self, arg):
        print("btnPush_Clicked", arg)

    def btnCheckable_clicked(self, state):
        print("clicked state :", state)

    def btnCheckable_Toggled(self, state):
        print("toggled state :", state)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
