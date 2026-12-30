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

        # 체크 박스 4개는 Designer에서 buttonGroup 이라는 버튼 그룹으로 묶어 두었다
        self.buttonGroup.setExclusive(False)       # 여러 개를 함께 체크할 수 있게

        # 연결은 그룹에 한 번만 하면 된다
        self.buttonGroup.buttonToggled.connect(self.Use_Lang)

    def Use_Lang(self, button, checked):
        # button : 시그널을 발생시킨 버튼 객체,  checked : 체크 상태
        print(button.text(), checked)

        langs = []
        for chk in self.buttonGroup.buttons():     # 그룹에 든 버튼을 차례로
            if chk.isChecked():
                langs.append(chk.text())

        if langs:
            self.lblMsg.setText('나는 ' + ', '.join(langs) + ' 언어를 사용할 수 있다')
        else:
            self.lblMsg.setText('나는 사용할 수 있는 언어가 없다')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
