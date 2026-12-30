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

    # 마우스 버튼을 눌렀을 때 Qt 가 불러 주는 event handler
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            name = '왼쪽'
        elif event.button() == Qt.RightButton:
            name = '오른쪽'
        else:
            name = '그 밖의'
        self.lblMouse.setText('마우스 : {} 버튼 ({}, {})'.format(name, event.x(), event.y()))

    # 키를 눌렀을 때 Qt 가 불러 주는 event handler
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()
        else:
            self.lblKey.setText('키 : {} (코드 {})'.format(event.text(), event.key()))

    # 창을 닫으려고 할 때 Qt 가 불러 주는 event handler
    def closeEvent(self, event):
        r = QMessageBox.question(self, '종료', '프로그램을 끝낼까요?',
                                 QMessageBox.Yes | QMessageBox.No)
        if r == QMessageBox.Yes:
            event.accept()      # 이벤트를 받아들인다 → 창이 닫힌다
        else:
            event.ignore()      # 이벤트를 무시한다 → 창이 닫히지 않는다


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
