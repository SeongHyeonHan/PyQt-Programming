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

        self.setMinimumSize(300, 200)      # 이보다 작아지지 않는다
        self.setMaximumSize(500, 300)      # 이보다 커지지 않는다

        # geometry + styleSheet
        self.lblBox.setGeometry(20, 20, 200, 40)
        self.lblBox.setStyleSheet('background-color: navy; color: yellow;')

        # enabled + statusTip
        self.btnOn.setStatusTip('사용할 수 있는 버튼입니다')
        self.btnOff.setEnabled(False)

        # setVisible : Designer 속성 창에는 없고 코드로만 바꾸는 속성
        self.btnToggle.setStatusTip('위쪽 Label을 숨기거나 다시 보여 줍니다')
        self.btnToggle.clicked.connect(self.toggle_label)

        self.statusBar()                   # 상태 바를 만들어 둔다

    def toggle_label(self):
        self.lblBox.setVisible(not self.lblBox.isVisible())
        print('geometry :', self.lblBox.geometry())
        print('visible  :', self.lblBox.isVisible())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
