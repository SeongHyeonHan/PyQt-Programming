import sys, subprocess
from PyQt5.QtCore import QDate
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

        # (1) normal indicator : 왼쪽에 놓인다. 시작할 때 오늘 날짜를 표시
        self.lblDate = QLabel(QDate.currentDate().toString('yyyy년 MM월 dd일'))
        self.statusbar.addWidget(self.lblDate)

        # (2) permanent indicator : 오른쪽에 놓이고 가려지지 않는다
        self.pBar = QProgressBar()
        self.pBar.setRange(0, 100)
        self.pBar.setMaximumWidth(130)
        self.statusbar.addPermanentWidget(self.pBar)

        # 스크롤 바를 움직이면 상태 바의 progress bar 가 따라 변한다
        self.hsbProgress.setRange(0, 100)
        self.hsbProgress.valueChanged.connect(self.pBar.setValue)

        # (3) temporary 메시지 : 달력에서 날짜를 클릭하면 3초 동안 표시
        self.calendar.clicked.connect(self.show_date)

    def show_date(self, date):
        msg = date.toString('yyyy년 MM월 dd일') + ' 을(를) 클릭했습니다'
        self.statusbar.showMessage(msg, 3000)       # 3000 ms = 3초


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
