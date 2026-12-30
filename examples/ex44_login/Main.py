import sys, subprocess
from PyQt5.QtCore import QRegExp
from PyQt5.QtGui import QRegExpValidator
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

        # 아이디 5개, 처음 비밀번호는 모두 123456
        self.users = {}
        for no in range(1000, 1005):
            self.users['AXQ' + str(no)] = '123456'

        self.linID.setInputMask('>AAA9999')                       # 16.5절
        self.linPW.setValidator(QRegExpValidator(QRegExp('[0-9]{6}'), self))
        self.linPW.setEchoMode(QLineEdit.Password)

        self.btnOK.clicked.connect(self.btnOK_clicked)
        self.btnChange.clicked.connect(self.btnChange_clicked)

    def check_input(self):
        # 두 칸이 모두 형식에 맞으면 True
        if self.linID.hasAcceptableInput() and self.linPW.hasAcceptableInput():
            return True
        QMessageBox.critical(self, 'Login', '아이디/비밀번호를 입력해 주세요')
        return False

    def btnOK_clicked(self):
        if not self.check_input():
            return
        user_id = self.linID.text()
        password = self.linPW.text()

        if user_id not in self.users:
            QMessageBox.warning(self, 'Login', '존재하지 않는 아이디 입니다')
        elif self.users[user_id] != password:
            QMessageBox.warning(self, 'Login', '비밀번호가 틀렸습니다.')
        else:
            QMessageBox.information(self, 'Login', '인증되었습니다')

    def btnChange_clicked(self):
        if not self.check_input():
            return
        user_id = self.linID.text()
        password = self.linPW.text()

        if user_id not in self.users:
            QMessageBox.warning(self, 'Login', '존재하지 않는 아이디 입니다')
            return

        r = QMessageBox.question(self, 'Login', '비밀번호를 변경하시겠습니까?',
                                 QMessageBox.Yes | QMessageBox.No)
        if r == QMessageBox.Yes:
            self.users[user_id] = password
            QMessageBox.information(self, 'Login', '비밀번호 변경 : ' + password)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
