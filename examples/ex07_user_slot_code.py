import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QPushButton


class Form(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('MainWindow')
        self.resize(260, 130)

        central = QWidget()
        self.setCentralWidget(central)

        self.lblMsg = QLabel('message', central)
        self.lblMsg.setGeometry(80, 20, 100, 20)
        self.lblMsg.setAlignment(Qt.AlignCenter)

        self.btnHello = QPushButton('Hello', central)
        self.btnHello.setGeometry(30, 60, 90, 35)

        self.btnWorld = QPushButton('World', central)
        self.btnWorld.setGeometry(140, 60, 90, 35)

        # 시그널/슬롯 연결
        self.btnHello.clicked.connect(self.print_hello)
        self.btnWorld.clicked.connect(self.print_world)

    def print_hello(self):
        self.lblMsg.setText("Hello")

    def print_world(self):
        self.lblMsg.setText("World")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
