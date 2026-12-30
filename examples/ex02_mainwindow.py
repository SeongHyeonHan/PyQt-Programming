import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QLabel


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('QMainWindow 연습')
        self.setGeometry(100, 100, 320, 160)

        # 1) 가운데 영역(Central widget)에 놓을 빈 판을 만든다
        central = QWidget()
        self.setCentralWidget(central)

        # 2) Central widget 위에 Label을 올린다 (부모 = central)
        label = QLabel('여기가 Central widget 영역입니다', central)
        label.move(40, 40)

        # 3) 메뉴 바와 상태 바는 QMainWindow가 이미 가지고 있다
        self.menuBar().addMenu('파일')
        self.statusBar().showMessage('여기가 Status Bar 영역입니다')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = MyWindow()
    w.show()
    sys.exit(app.exec_())
