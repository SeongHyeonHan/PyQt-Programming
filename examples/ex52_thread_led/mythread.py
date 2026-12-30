from PyQt5.QtCore import QThread, pyqtSignal


class MyThread(QThread):
    send_command = pyqtSignal(int)

    def __init__(self):
        super().__init__()
        self.running = False

    def run(self):
        cnt = 0
        self.running = True

        while self.running:
            self.msleep(100)
            if cnt == 10:
                cnt = 0
                self.send_command.emit(1)
            cnt += 1

    def stop(self):
        self.running = False

    def is_running(self):
        return self.running
