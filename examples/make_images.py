"""실습용 그림 파일 3개를 images 폴더에 만들어 주는 준비 프로그램.

    python make_images.py

한 번만 실행하면 된다. 가지고 있는 PNG 그림을 같은 이름으로 넣어도 된다.
"""
import os
import sys
from PyQt5.QtCore import Qt, QRectF
from PyQt5.QtGui import QPixmap, QPainter, QColor, QPen, QBrush
from PyQt5.QtWidgets import QApplication

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE_DIR, 'images')


def make_setting():
    """톱니바퀴 모양 아이콘 (64 x 64)"""
    pm = QPixmap(64, 64)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    p.translate(32, 32)
    p.setPen(Qt.NoPen)
    p.setBrush(QColor('#444444'))
    for i in range(8):                      # 톱니 8개
        p.save()
        p.rotate(i * 45)
        p.drawRoundedRect(QRectF(-6, -30, 12, 16), 3, 3)
        p.restore()
    p.drawEllipse(QRectF(-22, -22, 44, 44))  # 몸통
    p.setBrush(QColor('#f5a623'))
    p.drawEllipse(QRectF(-11, -11, 22, 22))  # 가운데 원
    p.end()
    pm.save(os.path.join(IMG_DIR, 'setting.png'))


def make_pattern():
    """바둑판 무늬 타일 (16 x 16)"""
    pm = QPixmap(16, 16)
    pm.fill(QColor('#ffffff'))
    p = QPainter(pm)
    p.fillRect(0, 0, 8, 8, QColor('#b0c4de'))
    p.fillRect(8, 8, 8, 8, QColor('#b0c4de'))
    p.end()
    pm.save(os.path.join(IMG_DIR, 'pattern.png'))


def make_border():
    """분홍색 테두리 (48 x 48)"""
    pm = QPixmap(48, 48)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    p.setPen(QPen(QColor('#ff8fa3'), 8))
    p.setBrush(QBrush(Qt.NoBrush))
    p.drawRoundedRect(QRectF(4, 4, 40, 40), 6, 6)
    p.end()
    pm.save(os.path.join(IMG_DIR, 'border.png'))


if __name__ == '__main__':
    app = QApplication(sys.argv)     # QPixmap을 쓰려면 먼저 필요하다
    os.makedirs(IMG_DIR, exist_ok=True)
    make_setting()
    make_pattern()
    make_border()
    print('images 폴더에 setting.png, pattern.png, border.png 를 만들었습니다.')
