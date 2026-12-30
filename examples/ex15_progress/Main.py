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

        # (1) minimum 과 maximum 이 모두 0 : '작업 중(busy)' 표시
        self.barBusy.setRange(0, 0)

        # (2) 기본 모양 : 0 ~ 100, 진행률(%p%) 표시
        self.barNormal.setRange(0, 100)
        self.barNormal.setValue(80)

        # (3) format : 표시되는 글자 바꾸기 (%v = 현재 값, %m = 최댓값)
        self.barFormat.setRange(0, 10)
        self.barFormat.setValue(7)
        self.barFormat.setFormat('%v / %m 단계')

        # (4) invertedAppearance : 반대쪽(오른쪽)부터 채운다
        self.barInverted.setValue(60)
        self.barInverted.setInvertedAppearance(True)

        # (5) orientation : 세로 방향, 글자는 숨김
        self.barVertical.setOrientation(Qt.Vertical)
        self.barVertical.setTextVisible(False)
        self.barVertical.setValue(40)

        # 버튼을 누르면 (2)번 바의 값을 10씩 올린다
        self.btnAdd.clicked.connect(self.add_value)
        self.btnReset.clicked.connect(self.barNormal.reset)

    def add_value(self):
        value = self.barNormal.value() + 10
        if value > self.barNormal.maximum():
            value = self.barNormal.maximum()
        self.barNormal.setValue(value)
        print('value :', self.barNormal.value())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
