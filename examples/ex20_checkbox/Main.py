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

        # ---------- (1) toggled 와 stateChanged 의 차이 ----------
        self.chk3State.setTristate(True)          # 3가지 상태를 갖게 한다
        self.chk3State.toggled.connect(self.chk3State_Toggled)
        self.chk3State.stateChanged.connect(self.chk3State_StateChanged)

        # ---------- (2) 체크한 언어를 Label에 표시 ----------
        # 네 개의 체크 박스를 하나의 슬롯에 연결한다
        self.chkC.toggled.connect(self.Use_Lang)
        self.chkCpp.toggled.connect(self.Use_Lang)
        self.chkJava.toggled.connect(self.Use_Lang)
        self.chkPython.toggled.connect(self.Use_Lang)
        self.Use_Lang()                            # 처음 메시지를 표시한다

    def chk3State_Toggled(self, checked):
        print('toggled', checked)

    def chk3State_StateChanged(self, state):
        print('state changed', state)
        print('checkState()', self.chk3State.checkState())
        print('isChecked()', self.chk3State.isChecked())

    def Use_Lang(self):
        langs = []
        if self.chkC.isChecked():
            langs.append('C')
        if self.chkCpp.isChecked():
            langs.append('C++')
        if self.chkJava.isChecked():
            langs.append('Java')
        if self.chkPython.isChecked():
            langs.append('Python')

        if langs:
            self.lblMsg.setText('나는 ' + ', '.join(langs) + ' 언어를 사용할 수 있다')
        else:
            self.lblMsg.setText('나는 사용할 수 있는 언어가 없다')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
