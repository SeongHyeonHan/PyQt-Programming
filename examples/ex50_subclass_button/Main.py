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
        self.pushButton.clicked.connect(self.my_click)
        self.pushButton_2.clicked.connect(self.show_count)

    def my_click(self):
        print('myButton clicked')
        self.show_count()

    def show_count(self):
        # getCount() 는 myButton 에 직접 만든 메서드
        self.label.setText('클릭 횟수 : {}'.format(self.pushButton.getCount()))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
