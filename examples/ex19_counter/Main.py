import sys, subprocess
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import *

GOAL = 10     # 목표 횟수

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

        self.setMinimumSize(340, 300)
        self.setMaximumSize(340, 300)          # 크기를 고정한다

        # ---------- 1. 속성 설정 ----------
        self.lblTitle.setAlignment(Qt.AlignCenter)
        self.lblTitle.setStyleSheet(
            'background-color: navy; color: white; font: bold 13pt;')

        self.lcdCount.setDigitCount(2)
        self.lcdCount.setSegmentStyle(QLCDNumber.Flat)

        self.lblGoal.setText('/ %d 잔' % GOAL)
        self.lblGoal.setStyleSheet('font: 16pt;')

        self.barCount.setRange(0, GOAL)
        self.barCount.setValue(0)

        self.btnAdd.setShortcut('Ctrl+P')
        self.btnAdd.setStatusTip('Ctrl+P 를 눌러도 됩니다')
        self.btnLock.setCheckable(True)        # 눌린 상태가 유지되는 버튼

        self.lblMsg.setAlignment(Qt.AlignCenter)
        self.statusBar()

        # ---------- 2. 시그널/슬롯 연결 ----------
        self.btnAdd.clicked.connect(self.add_count)
        self.btnReset.clicked.connect(self.reset_count)
        self.btnLock.toggled.connect(self.lock_buttons)
        # ProgressBar의 값이 바뀌면 LCD가 그 숫자를 표시한다
        self.barCount.valueChanged.connect(self.lcdCount.display)

    # ---------- 3. 슬롯 ----------
    def add_count(self):
        count = self.barCount.value()
        if count < GOAL:
            count = count + 1
            self.barCount.setValue(count)

        if count == GOAL:
            self.lblMsg.setText('목표 달성! 수고했어요')
            self.lblMsg.setStyleSheet('color: green; font: bold;')
            self.btnAdd.setEnabled(False)
        else:
            self.lblMsg.setText('%d 잔 남았습니다' % (GOAL - count))

    def reset_count(self):
        self.barCount.setValue(0)
        self.lblMsg.setText('버튼을 눌러 기록을 시작하세요')
        self.lblMsg.setStyleSheet('')
        self.btnAdd.setEnabled(not self.btnLock.isChecked())

    def lock_buttons(self, checked):
        # checked 가 True 이면 잠금 상태
        self.btnAdd.setEnabled(not checked and self.barCount.value() < GOAL)
        self.btnReset.setEnabled(not checked)
        if checked:
            self.btnLock.setText('잠금 해제')
        else:
            self.btnLock.setText('잠금')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
