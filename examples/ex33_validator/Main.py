import sys, subprocess
from PyQt5.QtCore import QRegExp
from PyQt5.QtGui import QIntValidator, QDoubleValidator, QRegExpValidator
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

        # ---------- inputMask : 글자의 '형태'를 정한다 ----------
        self.linID.setInputMask('>AAA9999')              # AXQ1234 형식
        self.linPhone.setInputMask('999-9999-9999')      # 010-1234-5678

        # ---------- validator : 값의 '범위'나 '규칙'을 정한다 ----------
        # 국어 점수 : 0 ~ 100 점 (정수)
        self.linScore.setValidator(QIntValidator(0, 100, self))

        # 백분위 : 0.00 ~ 100.00 % (실수, 소수 둘째 자리까지)
        valDouble = QDoubleValidator(0.0, 100.0, 2, self)
        valDouble.setNotation(QDoubleValidator.StandardNotation)
        self.linPercent.setValidator(valDouble)

        # 비밀번호 : 숫자/문자 6자리
        self.linPassword.setValidator(
            QRegExpValidator(QRegExp('[A-Za-z0-9]{6}'), self))
        self.linPassword.setEchoMode(QLineEdit.Password)

        # IP 주소 : 0 ~ 255 사이의 수 네 개를 점으로 연결
        ipRange = "(?:[0-1]?[0-9]?[0-9]|2[0-4][0-9]|25[0-5])"
        ipRegex = QRegExp("^" + ipRange + "\\." + ipRange
                          + "\\." + ipRange + "\\." + ipRange + "$")
        self.linIP.setValidator(QRegExpValidator(ipRegex, self))

        self.btnOK.clicked.connect(self.btnOK_clicked)

    def btnOK_clicked(self):
        # 확인을 누르면 유효하지 않은 항목의 이름을 모아 출력한다
        invalid = []
        for lin in self.findChildren(QLineEdit):
            if not lin.hasAcceptableInput():
                label = self.formLayout.labelForField(lin)   # 짝이 되는 Label
                invalid.append(label.text())

        if invalid:
            self.lblMsg.setText('invalid : ' + ', '.join(invalid))
        else:
            self.lblMsg.setText('모든 항목이 유효합니다')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
