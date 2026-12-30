import sys, subprocess
from PyQt5.QtWidgets import *

ITEMS = ['item1', 'item2', 'item3']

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

        self.cmbEdit.setEditable(True)             # 사용자가 직접 입력할 수 있다
        for cmb in (self.cmbActivate, self.cmbHighlight,
                    self.cmbNoEdit, self.cmbEdit):
            cmb.addItems(ITEMS)                    # 항목 3개를 한 번에 추가

        # 같은 이름의 시그널이 두 가지일 때는 [type] 으로 고른다
        self.cmbActivate.activated['QString'].connect(self.on_activated_text)
        self.cmbActivate.activated['int'].connect(self.on_activated_index)
        self.cmbHighlight.highlighted['QString'].connect(self.on_highlighted)

        self.cmbNoEdit.currentIndexChanged['int'].connect(self.on_index_changed)
        self.cmbNoEdit.currentTextChanged.connect(self.on_text_changed)
        self.cmbEdit.currentIndexChanged['int'].connect(self.on_index_changed)
        self.cmbEdit.currentTextChanged.connect(self.on_text_changed)

        self.btnMethod.clicked.connect(self.btnMethod_clicked)

    def on_activated_text(self, text):
        print('activated(QString) :', text)

    def on_activated_index(self, index):
        print('activated(int) :', index)

    def on_highlighted(self, text):
        print('highlighted :', text)

    def on_index_changed(self, index):
        print('currentIndexChanged :', index)

    def on_text_changed(self, text):
        print('currentTextChanged :', text)

    def btnMethod_clicked(self):
        print('count() :', self.cmbEdit.count())
        print('currentIndex() :', self.cmbEdit.currentIndex())
        print('currentText() :', self.cmbEdit.currentText())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
