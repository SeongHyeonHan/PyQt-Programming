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

        dials = [self.dialR, self.dialG, self.dialB]
        lcds = [self.lcdR, self.lcdG, self.lcdB]
        for col in range(3):
            dials[col].setRange(0, 255)            # 색의 값은 0 ~ 255
            dials[col].setNotchesVisible(True)
            lcds[col].setDigitCount(3)
            lcds[col].setMinimumHeight(35)
            # Dial 의 값 -> LCD 표시 (직접 연결)
            dials[col].valueChanged.connect(lcds[col].display)
            # Dial 의 값 -> 색 바꾸기 (사용자 슬롯)
            dials[col].valueChanged.connect(self.change_color)

        self.lblColor.setAlignment(Qt.AlignCenter)
        self.lblColor.setMinimumHeight(45)
        self.change_color()                        # 처음 색을 표시한다

    def change_color(self):
        r = self.dialR.value()
        g = self.dialG.value()
        b = self.dialB.value()
        back_color = f'rgb({r}, {g}, {b})'
        fore_color = f'rgb({r ^ 255}, {g ^ 255}, {b ^ 255})'   # 반전 색
        self.lblColor.setStyleSheet(
            f'background-color: {back_color}; color: {fore_color};')
        self.lblColor.setText(back_color)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
