import sys, subprocess
from PyQt5.QtWidgets import *

GUI_FILE_NAME = 'gui'
subprocess.run([
    sys.executable,
    '-m', 'PyQt5.uic.pyuic',
    '-x', f'{GUI_FILE_NAME}.ui',
    '-o', f'{GUI_FILE_NAME}.py'
])
from gui import Ui_MainWindow
from mythread import MyThread


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.toggle = 0

        # Thread 생성 및 시그널 슬롯 연결
        self.mythread = MyThread()
        self.mythread.send_command.connect(self.handle_command)

        self.btnStart.clicked.connect(self.start_click)
        self.btnStop.clicked.connect(self.stop_click)

    def handle_command(self, cmd):
        print(f"handle_command {cmd}")
        if cmd == 1:
            self.toggle ^= 1
            if self.toggle:
                self.lblRedLED.setStyleSheet("background-color: red")
            else:
                self.lblRedLED.setStyleSheet("background-color: black")

    def start_click(self):
        print('start')
        if self.mythread.is_running():
            print("already started")
            return
        self.mythread.start()

    def stop_click(self):
        print('stop')
        self.mythread.stop()

    def closeEvent(self, event):
        # 창을 닫기 전에 스레드를 멈추고, 완전히 끝날 때까지 기다린다
        self.mythread.stop()
        self.mythread.wait()
        event.accept()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
