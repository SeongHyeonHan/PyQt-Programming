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

        # 해결책 2 : 컨테이너 widget 에 나누어 배치한다
        #   학년 버튼 3개 -> grpGrade,  성별 버튼 2개 -> grpGender (Designer에서 배치)
        self.rdoGrade1.setChecked(True)
        self.rdoMale.setChecked(True)

        self.btnOK.clicked.connect(self.btnOK_Click)

    def checked_text(self, container):
        # container 안의 라디오 버튼 중 선택된 것의 글자를 돌려준다
        for rdo in container.findChildren(QRadioButton):
            if rdo.isChecked():
                return rdo.text()
        return ''

    def btnOK_Click(self):
        year = self.checked_text(self.grpGrade)
        gender = self.checked_text(self.grpGender)
        self.lblMsg.setText('{} {} 입니다.'.format(year, gender))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
