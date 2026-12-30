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

        # (1) 정수 표시
        self.lcdInt.display(1234)

        # (2) 실수 표시 + smallDecimalPoint
        self.lcdFloat.setSmallDecimalPoint(True)
        self.lcdFloat.display(3.14)

        # (3) 16진수 표시 + Flat 모양
        self.lcdHex.setMode(QLCDNumber.Hex)
        self.lcdHex.setSegmentStyle(QLCDNumber.Flat)
        self.lcdHex.display(255)

        # (4) 문자열 표시 + 자릿수 8칸
        self.lcdStr.setDigitCount(8)
        self.lcdStr.display('12:30:45')

        # 현재 값 읽어 보기
        print('value    :', self.lcdFloat.value())
        print('intValue :', self.lcdFloat.intValue())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
