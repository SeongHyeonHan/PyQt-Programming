import sys, subprocess
from PyQt5.QtCore import Qt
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

        self.expr = ''                      # 지금까지 누른 수식 문자열

        # ---------- 표시 창 ----------
        self.lblDisplay.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.lblDisplay.setMinimumHeight(50)
        self.lblDisplay.setStyleSheet(
            'background-color: white; border: 1px solid gray;'
            'font: 16pt; padding: 4px;')

        # ---------- 버튼 ----------
        # 모든 버튼이 창 크기에 맞춰 가로, 세로로 늘어나게 한다
        for btn in self.findChildren(QPushButton):
            btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # ---------- 시그널/슬롯 연결 ----------
        # 수식에 들어가는 버튼 17개는 Designer에서 keyGroup 으로 묶어 두었다
        self.keyGroup.buttonClicked.connect(self.key_clicked)
        self.btnBack.clicked.connect(self.back_clicked)
        self.btnClear.clicked.connect(self.clear_clicked)
        self.btnEqual.clicked.connect(self.equal_clicked)

    def show_expr(self):
        if self.expr:
            self.lblDisplay.setText(self.expr)
        else:
            self.lblDisplay.setText('0')

    def key_clicked(self, button):
        self.expr = self.expr + button.text()     # 누른 글자를 뒤에 붙인다
        self.show_expr()

    def back_clicked(self):
        self.expr = self.expr[:-1]                # 마지막 한 글자 지우기
        self.show_expr()

    def clear_clicked(self):
        self.expr = ''                            # 모두 지우기
        self.show_expr()

    def equal_clicked(self):
        try:
            result = eval(self.expr)              # 수식 문자열을 계산한다
            self.expr = str(result)
            self.show_expr()
        except ZeroDivisionError:
            self.lblDisplay.setText('0으로 나눌 수 없습니다')
            self.expr = ''
        except Exception as e:
            print('오류 :', e)
            self.lblDisplay.setText('잘못된 수식입니다')
            self.expr = ''


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
