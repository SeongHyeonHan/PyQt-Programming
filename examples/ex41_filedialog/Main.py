import sys, subprocess
from PyQt5.QtCore import QFileInfo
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

        self.btnOpenFile.clicked.connect(self.open_file)
        self.btnSaveFile.clicked.connect(self.save_file)
        self.btnDir.clicked.connect(self.select_dir)
        self.btnDirUrl.clicked.connect(self.select_dir_url)

    def open_file(self):
        # (parent, caption, directory, filter, initialFilter)
        file_info = QFileDialog.getOpenFileName(
            self, '파일 열기', '',
            '모든 파일(*.*);;이미지 파일(*.jpg *.png);;텍스트 파일(*.txt)',
            '텍스트 파일(*.txt)')
        print('getOpenFileName :', file_info)      # (파일 경로, 선택한 필터)
        path = file_info[0]
        if path:                                   # 취소하면 빈 문자열이다
            finfo = QFileInfo(path)                # 방법 1 : QFileInfo 클래스
            self.lblOpen.setText(finfo.fileName())

    def save_file(self):
        path, selected = QFileDialog.getSaveFileName(
            self, '파일 저장', '', '텍스트 파일(*.txt);;모든 파일(*.*)')
        print('getSaveFileName :', (path, selected))
        if path:
            self.lblSave.setText(path.split('/')[-1])   # 방법 2 : split

    def select_dir(self):
        path = QFileDialog.getExistingDirectory(self, '폴더 선택', '')
        print('getExistingDirectory :', path)
        if path:
            self.linDir.setText(path)

    def select_dir_url(self):
        url = QFileDialog.getExistingDirectoryUrl(self, '폴더 선택')
        print('getExistingDirectoryUrl :', url)
        if not url.isEmpty():
            text = url.toString()                  # QUrl -> 문자열
            self.linUrl.setText(text)
            self.lblUrl.setText('<a href="{0}">{0}</a>'.format(text))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
