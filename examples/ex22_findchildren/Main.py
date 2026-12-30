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

        self.btnOK.clicked.connect(self.btnOK_Click)

    def btnOK_Click(self):
        # groupBox 안의 QCheckBox 를 모두 찾아, 체크된 것의 글자만 모은다
        list_checkbox = [chkbox.text()
                         for chkbox in self.groupBox.findChildren(QCheckBox)
                         if chkbox.isChecked()]

        if list_checkbox:
            self.lblMsg.setText(f'나는 {",".join(list_checkbox)} 언어를 사용할 수 있다.')
        else:
            self.lblMsg.setText('나는 사용할 수 있는 언어가 없다.')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
