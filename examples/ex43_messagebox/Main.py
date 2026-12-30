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

        # ---------- static function ----------
        self.btnCritical.clicked.connect(self.static_critical)
        self.btnInformation.clicked.connect(self.static_information)
        self.btnQuestion.clicked.connect(self.static_question)
        self.btnWarning.clicked.connect(self.static_warning)

        # ---------- property-based API ----------
        self.btnProperty.clicked.connect(self.prop_api)
        self.btnCritical2.clicked.connect(self.prop_critical)
        self.btnInformation2.clicked.connect(self.prop_information)
        self.btnQuestion2.clicked.connect(self.prop_question)
        self.btnWarning2.clicked.connect(self.prop_warning)
        self.btnUser.clicked.connect(self.user_button)

    # ===== static function : 한 줄로 메시지 박스를 띄우고 누른 버튼을 돌려받는다 =====
    def static_critical(self):
        r = QMessageBox.critical(self, 'critical', '심각한 문제가 발생했습니다.',
                                 QMessageBox.Retry | QMessageBox.Abort,
                                 QMessageBox.Retry)
        if r == QMessageBox.Retry:
            print('Retry 를 눌렀습니다')
        else:
            print('Abort 를 눌렀습니다')

    def static_information(self):
        r = QMessageBox.information(self, 'information', '저장했습니다.')
        print('information :', r == QMessageBox.Ok)

    def static_question(self):
        r = QMessageBox.question(self, 'question', '저장하시겠습니까?',
                                 QMessageBox.Yes | QMessageBox.No,
                                 QMessageBox.No)
        if r == QMessageBox.Yes:
            print('Yes 를 눌렀습니다')
        else:
            print('No 를 눌렀습니다')

    def static_warning(self):
        r = QMessageBox.warning(self, 'warning', '저장하지 않은 내용이 있습니다.',
                                QMessageBox.Ok | QMessageBox.Cancel)
        print('warning :', r == QMessageBox.Ok)

    # ===== property-based API : 객체를 만들고 속성을 하나씩 정한 뒤 exec_() =====
    def prop_api(self):
        msg = QMessageBox(self)
        msg.setWindowTitle('WindowTitle: 타이틀')
        msg.setText('Text: 간단한 메시지 입니다')
        msg.setInformativeText('InformativeText: 추가 정보제공 메시지')
        msg.setDetailedText('DetailedText\n자세한 정보는 이곳에 출력 가능')
        msg.setIcon(QMessageBox.Critical)
        msg.setStandardButtons(QMessageBox.Save | QMessageBox.Discard
                               | QMessageBox.Cancel)
        msg.setDefaultButton(QMessageBox.Save)       # Enter 키
        msg.setEscapeButton(QMessageBox.Cancel)      # Esc 키
        r = msg.exec_()
        print('Save :', r == QMessageBox.Save)

    def show_box(self, icon, title, text, buttons):
        # static function 과 같은 모양의 메시지 박스를 property-based 로 만든다
        msg = QMessageBox(self)
        msg.setIcon(icon)
        msg.setWindowTitle(title)
        msg.setText(text)
        msg.setStandardButtons(buttons)
        return msg.exec_()

    def prop_critical(self):
        r = self.show_box(QMessageBox.Critical, 'critical',
                          '심각한 문제가 발생했습니다.',
                          QMessageBox.Retry | QMessageBox.Abort)
        print('Retry :', r == QMessageBox.Retry)

    def prop_information(self):
        self.show_box(QMessageBox.Information, 'information',
                      '저장했습니다.', QMessageBox.Ok)

    def prop_question(self):
        r = self.show_box(QMessageBox.Question, 'question',
                          '저장하시겠습니까?', QMessageBox.Yes | QMessageBox.No)
        print('Yes :', r == QMessageBox.Yes)

    def prop_warning(self):
        r = self.show_box(QMessageBox.Warning, 'warning',
                          '저장하지 않은 내용이 있습니다.',
                          QMessageBox.Ok | QMessageBox.Cancel)
        print('Ok :', r == QMessageBox.Ok)

    def user_button(self):
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Information)
        msg.setWindowTitle('사용자 버튼 만들기')
        msg.setText('사용자 버튼 만드는 법')
        # addButton(글자, ButtonRole) 은 만들어진 QPushButton 을 돌려준다
        btnCancel = msg.addButton('User Cancel', QMessageBox.RejectRole)
        btnAbort = msg.addButton(QMessageBox.Abort)          # 표준 버튼도 추가 가능
        btnOk = msg.addButton('User OK', QMessageBox.AcceptRole)
        msg.exec_()

        clicked = msg.clickedButton()                # 눌린 버튼 객체
        if clicked == btnOk:
            print('User OK 를 눌렀습니다')
        elif clicked == btnCancel:
            print('User Cancel 을 눌렀습니다')
        else:
            print('Abort 를 눌렀습니다')
        print('AcceptRole 인가 :', msg.buttonRole(clicked) == QMessageBox.AcceptRole)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
