import os
import sys
from PyQt5.QtWidgets import *
from PyQt5 import uic

UI_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gui_msg.ui')
form_class, base_class = uic.loadUiType(UI_PATH)


class Form(base_class, form_class):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # 시그널/슬롯 연결
        self.btnHello.clicked.connect(self.print_hello)
        self.btnWorld.clicked.connect(self.print_world)

    def print_hello(self):
        self.lblMsg.setText("Hello")

    def print_world(self):
        self.lblMsg.setText("World")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
