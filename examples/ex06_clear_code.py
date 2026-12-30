import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QPushButton


class Form(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('MainWindow')
        self.resize(200, 130)

        central = QWidget()
        self.setCentralWidget(central)

        self.lblHello = QLabel('Hello World', central)
        self.lblHello.setGeometry(50, 15, 100, 20)
        self.lblHello.setAlignment(Qt.AlignCenter)

        self.btnClear = QPushButton('clear', central)
        self.btnClear.setGeometry(50, 55, 100, 35)

        # 송신자.시그널.connect(수신자.슬롯)
        self.btnClear.clicked.connect(self.lblHello.clear)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
