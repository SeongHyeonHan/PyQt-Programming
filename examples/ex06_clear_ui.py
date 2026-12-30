import os
import sys
from PyQt5.QtWidgets import *
from PyQt5 import uic

# 이 .py 파일과 같은 폴더에 있는 gui_clear.ui 를 찾는다
UI_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gui_clear.ui')
form_class, base_class = uic.loadUiType(UI_PATH)


class Form(base_class, form_class):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        # 시그널/슬롯 연결은 Designer에서 이미 해 두었으므로
        # 여기에는 아무 코드도 필요 없다.


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
