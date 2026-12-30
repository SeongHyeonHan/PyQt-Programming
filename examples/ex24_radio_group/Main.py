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

        self.year = '1학년'
        self.gender = '남자'

        # 해결책 1 : 버튼 그룹으로 관리한다
        #   학년 버튼 3개 -> btnGrpGrade,  성별 버튼 2개 -> btnGrpGender (Designer에서 지정)

        # 변수의 처음 값과 화면이 같도록 미리 선택해 둔다
        self.rdoGrade1.setChecked(True)
        self.rdoMale.setChecked(True)

        self.btnOK.clicked.connect(self.btnOK_Click)
        # radio 버튼의 시그널 슬롯 연결
        self.btnGrpGrade.buttonClicked.connect(self.btnGrade_Click)
        self.btnGrpGender.buttonClicked.connect(self.btnGender_Click)

    def btnOK_Click(self):
        self.lblMsg.setText('{} {} 입니다.'.format(self.year, self.gender))

    def btnGrade_Click(self, radio_btn):
        self.year = radio_btn.text()

    def btnGender_Click(self, radio_btn):
        self.gender = radio_btn.text()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
