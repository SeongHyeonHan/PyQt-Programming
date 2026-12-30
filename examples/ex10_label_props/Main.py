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

        # (1) textFormat : 같은 글자를 RichText / PlainText 로 표시
        self.lblRich.setTextFormat(Qt.RichText)
        self.lblRich.setText('<b>textFormat</b> <i>RichText</i>')

        self.lblPlain.setTextFormat(Qt.PlainText)
        self.lblPlain.setText('<b>textFormat</b> <i>RichText</i>')

        # (2) frameShape / frameShadow / styleSheet(글꼴)
        self.lblFrame.setFrameShape(QFrame.Box)
        self.lblFrame.setFrameShadow(QFrame.Raised)
        self.lblFrame.setAlignment(Qt.AlignCenter)
        self.lblFrame.setStyleSheet('font: 16pt "HY궁서B";')

        # (3) 줄 바꿈 / 색 / indent
        self.lblWrap.setText('Word\nWrap')
        self.lblWrap.setWordWrap(True)
        self.lblWrap.setIndent(10)
        self.lblWrap.setStyleSheet(
            'background-color: rgb(0, 0, 0); color: rgb(255, 255, 127);')

        # (4) openExternalLinks : 클릭하면 웹 브라우저가 열린다
        self.lblLink.setText(
            '<a href="https://www.riverbankcomputing.com/software/pyqt/">'
            'PyQt 홈페이지 연결</a>')
        self.lblLink.setOpenExternalLinks(True)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
