import sys, subprocess
from PyQt5.QtGui import QFont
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

        # ---------- File 메뉴 : action 마다 슬롯을 만들어 triggered 에 연결 ----------
        self.actionNew.triggered.connect(self.newFile)
        self.actionOpen.triggered.connect(self.openFile)
        self.actionSave.triggered.connect(self.saveFile)
        self.actionSave_As.triggered.connect(self.saveAsFile)
        self.actionClose.triggered.connect(self.closeApp)

        # ---------- Edit 메뉴 : 이미 있는 슬롯에 바로 연결 ----------
        self.actionCopy.triggered.connect(self.txtEdit.copy)
        self.actionCut.triggered.connect(self.txtEdit.cut)
        self.actionPaste.triggered.connect(self.txtEdit.paste)
        self.actionUndo.triggered.connect(self.txtEdit.undo)
        self.actionRedo.triggered.connect(self.txtEdit.redo)

        # checkable action : 체크 상태가 바뀌면 toggled(bool) 이 발생한다
        self.actionBold.toggled.connect(self.set_bold)
        self.actionItalic.toggled.connect(self.txtEdit.setFontItalic)
        self.actionUnderline.toggled.connect(self.txtEdit.setFontUnderline)

        # 메뉴(QMenu)의 triggered 는 선택된 QAction 을 전달한다
        self.menuEdit.triggered.connect(self.edit_triggered)

    def newFile(self):
        print('newFile')

    def openFile(self):
        print('openFile')

    def saveFile(self):
        print('saveFile')

    def saveAsFile(self):
        print('saveAsFile')

    def closeApp(self):
        QApplication.exit()                 # 프로그램 종료

    def set_bold(self, checked):
        if checked:
            self.txtEdit.setFontWeight(QFont.Bold)
        else:
            self.txtEdit.setFontWeight(QFont.Normal)

    def edit_triggered(self, action):
        print('Edit 메뉴 :', action.text(), '/ checked :', action.isChecked())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
