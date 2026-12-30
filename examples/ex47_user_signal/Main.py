import sys, subprocess
from PyQt5.QtWidgets import *

MAIN_FILE_NAME = 'main_wnd'
DIALOG_FILE_NAME = 'dialog'
subprocess.run([
    sys.executable,
    '-m', 'PyQt5.uic.pyuic',
    '-x', f'{MAIN_FILE_NAME}.ui',
    '-o', f'{MAIN_FILE_NAME}.py'
])
subprocess.run([
    sys.executable,
    '-m', 'PyQt5.uic.pyuic',
    '-x', f'{DIALOG_FILE_NAME}.ui',
    '-o', f'{DIALOG_FILE_NAME}.py'
])
from main_wnd import Ui_MainWindow
from dialog import Ui_Dialog
from PyQt5.QtCore import Qt, pyqtSignal


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.actionHobby.triggered.connect(self.show_dialog)

    def show_dialog(self):
        dlg = dlgForm(self, name=self.editName.text())

        # 발생한 user_signal 을 print_info 슬롯에 연결
        dlg.user_signal.connect(self.print_info)
        dlg.open()

    def print_info(self, tinfo):
        # 다이얼로그에서 넘겨받은 tinfo 를 main window 에 표시
        nick = tinfo[0]
        hobby = ','.join(tinfo[1])
        if nick == '':
            nick = '없음'
        if hobby == '':
            hobby = '없음'
        self.lblNick.setText('닉네임 : ' + nick)
        self.lblHobby.setText('취미 : ' + hobby)
        self.lblGender.setText('성별 : ' + tinfo[2])


class dlgForm(QDialog, Ui_Dialog):
    # 사용자 정의 시그널 : 반드시 클래스 변수로 만든다
    user_signal = pyqtSignal(tuple)

    def __init__(self, parent=None, flag=Qt.Dialog, name=None):
        super().__init__(parent, flag)
        self.setupUi(self)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.reject)
        self.buttonBox.clicked.connect(self.btn_clicked)
        self.editNick.setText(name)

    def btn_clicked(self, btn):
        # 눌린 버튼이 OK 버튼이면 user_signal 발생
        if btn == self.buttonBox.button(QDialogButtonBox.Ok):
            self.user_signal.emit(self.getInfo())

    def getNick(self):
        # 닉네임 리턴
        return self.editNick.text()

    def getHobby(self):
        # 선택된 취미를 list 로 만들어 리턴
        lst_hobby = [chklist.text()
                     for chklist in self.groupHobby.findChildren(QCheckBox)
                     if chklist.isChecked()]
        return lst_hobby

    def getGender(self):
        # 선택된 성별을 문자열로 리턴
        if self.rdoFemale.isChecked():
            gender = '여자'
        elif self.rdoMale.isChecked():
            gender = '남자'
        else:
            gender = '모름'
        return gender

    def getInfo(self):
        r = self.getNick(), self.getHobby(), self.getGender()
        return r


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
