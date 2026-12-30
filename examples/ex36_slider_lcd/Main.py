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

        self.dial.setNotchesVisible(True)          # 눈금 표시
        for widget in (self.Hslider, self.Vslider, self.dial):
            widget.setRange(0, 99)                 # minimum, maximum

        for lcd in (self.lcdH, self.lcdV, self.lcdDial):
            lcd.setDigitCount(2)
            lcd.setMinimumSize(60, 35)

        # widget 이 제공하는 시그널과 슬롯을 직접 연결한다
        self.Hslider.valueChanged.connect(self.lcdH.display)
        self.Vslider.valueChanged.connect(self.lcdV.display)
        self.dial.valueChanged.connect(self.lcdDial.display)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
