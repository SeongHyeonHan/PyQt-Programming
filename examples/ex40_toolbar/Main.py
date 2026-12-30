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

        # ---------- action 에 아이콘 넣기 (Qt 가 기본으로 가진 아이콘 사용) ----------
        style = self.style()
        self.actionNew.setIcon(style.standardIcon(QStyle.SP_FileIcon))
        self.actionOpen.setIcon(style.standardIcon(QStyle.SP_DialogOpenButton))
        self.actionSave.setIcon(style.standardIcon(QStyle.SP_DialogSaveButton))

        # ---------- 툴 바에 widget 추가 : 글자 크기를 고르는 콤보 박스 ----------
        self.cmbSize = QComboBox()
        self.cmbSize.addItems(['9', '12', '16', '24'])
        self.toolBar.addWidget(self.cmbSize)
        self.cmbSize.currentTextChanged.connect(self.set_size)

        # ---------- 연결은 메뉴 예제와 같다 (action 에 한 번만 연결) ----------
        self.actionNew.triggered.connect(self.newFile)
        self.actionOpen.triggered.connect(self.openFile)
        self.actionSave.triggered.connect(self.saveFile)
        self.actionSave_As.triggered.connect(self.saveAsFile)
        self.actionClose.triggered.connect(self.closeApp)
        self.actionBold.toggled.connect(self.set_bold)
        self.actionItalic.toggled.connect(self.txtEdit.setFontItalic)
        self.actionUnderline.toggled.connect(self.txtEdit.setFontUnderline)

        # 툴 바의 버튼이 눌리면 actionTriggered(QAction) 이 발생한다
        self.toolBar.actionTriggered.connect(self.toolbar_triggered)

    def newFile(self):
        print('newFile')

    def openFile(self):
        print('openFile')

    def saveFile(self):
        print('saveFile')

    def saveAsFile(self):
        print('saveAsFile')

    def closeApp(self):
        QApplication.exit()

    def set_bold(self, checked):
        if checked:
            self.txtEdit.setFontWeight(QFont.Bold)
        else:
            self.txtEdit.setFontWeight(QFont.Normal)

    def set_size(self, text):
        self.txtEdit.setFontPointSize(int(text))

    def toolbar_triggered(self, action):
        print('툴 바 :', action.text())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
