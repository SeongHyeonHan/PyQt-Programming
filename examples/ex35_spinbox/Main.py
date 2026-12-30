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

        # (1) 접미사(suffix) : 2019년
        self.spnYear.setRange(2000, 2030)          # minimum, maximum
        self.spnYear.setValue(2019)
        self.spnYear.setSuffix('년')

        # (2) 접두사(prefix) + wrapping : No.1 ~ No.5 를 순환
        self.spnNo.setRange(1, 5)
        self.spnNo.setPrefix('No.')
        self.spnNo.setWrapping(True)

        # (3) singleStep : 한 번에 10씩 변한다
        self.spnStep.setRange(0, 100)
        self.spnStep.setSingleStep(10)

        # (4) 실수 입력 : 소수 둘째 자리까지, 0.25씩
        self.dspnRate.setRange(0.0, 10.0)
        self.dspnRate.setDecimals(2)
        self.dspnRate.setSingleStep(0.25)
        self.dspnRate.setValue(1.5)

        self.spnYear.valueChanged.connect(self.value_changed)
        self.spnNo.valueChanged.connect(self.value_changed)
        self.spnStep.valueChanged.connect(self.value_changed)
        self.dspnRate.valueChanged.connect(self.value_changed)

    def value_changed(self, value):
        self.lblMsg.setText('바뀐 값 : {}'.format(value))
        print('value :', value, '/ text :', self.sender().text())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
