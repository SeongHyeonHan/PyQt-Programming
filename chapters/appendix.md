[📚 목차](../README.md) &nbsp;|&nbsp; [← 34장](ch34_summary.md)

# 부록 그림 준비 · 예제 파일 목록 · 확인 문제의 답

## 부록 A. 실습용 그림을 만드는 make_images.py

6장의 그림 예제에 필요한 PNG 파일 세 개를 만들어 주는 프로그램입니다. 함께 드리는 예제 파일에는 그림이 이미 들어 있으므로 실행하지 않아도 됩니다. 직접 만들 때는 실습 폴더에 저장하고 실행하면 `images` 폴더와 그림이 생기며, 이 폴더를 그림을 쓰는 예제 폴더(ex11, ex11b, ex12, ex13) 안에 복사해 넣습니다. 그림을 그리는 코드(QPainter)는 이 교재의 범위를 벗어나므로 이해하지 않아도 됩니다. 가지고 있는 PNG 그림을 같은 이름으로 `images` 폴더에 넣어도 됩니다.

<b>터미널에 입력</b>

```bash
python make_images.py
```

📄 <b>[make_images.py](../examples/make_images.py)</b>

```python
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
```

## 부록 B. 예제 파일 목록

| 파일 / 폴더 | 장 | 내용 | 실행 전에 필요한 것 |
|---|---|---|---|
| <b>ex01_hello.py</b> | 2 | Hello World | — |
| <b>ex02_mainwindow.py</b> | 2 | QMainWindow의 구조 | — |
| <b>ex03_ui_to_py.py</b> | 3 | UI 적용 1: 변환한 .py import | gui.ui → pyuic로 gui.py 생성 |
| <b>ex04_loaduitype.py</b> | 3 | UI 적용 2: loadUiType | gui.ui |
| <b>ex05_os_system.py</b> | 3 | UI 적용 3: os.system | gui.ui |
| <b>ex05b_main_template/</b> | 3 | 수업에서 쓰는 Main.py 기본 틀 | — |
| <b>ex06_clear_ui.py</b> | 4 | 버튼으로 Label 지우기 (.ui 사용) | gui_clear.ui |
| <b>ex06_clear_code.py</b> | 4 | 같은 내용, 코드만으로 | — |
| <b>ex07_user_slot_ui.py</b> | 4 | 사용자 슬롯 (.ui 사용) | gui_msg.ui |
| <b>ex07_user_slot_code.py</b> | 4 | 같은 내용, 코드만으로 | — |
| <b>ex08_types/</b> | 4 | 시그널·슬롯의 type 출력 | — |
| <b>ex09_qwidget_props/</b> | 5 | QWidget 공통 속성 | — |
| <b>ex10_label_props/</b> | 6 | QLabel 속성 연습 | — |
| <b>ex11_pixmap/</b> | 6 | QPixmap 활용 | images 폴더 (포함) |
| <b>ex11b_pixmap_scaled/</b> | 6 | scaled 계열 함수 비교 | images 폴더 (포함) |
| <b>ex12_resource/</b> | 6 | Resource File 활용 | res.qrc → pyrcc5로 res_rc.py 생성 |
| <b>ex13_label_bg/</b> | 6 | Label의 background 이미지 | res.qrc → pyrcc5로 res_rc.py 생성 |
| <b>ex14_lcd/</b> | 7 | QLCDNumber 속성 | — |
| <b>ex15_progress/</b> | 8 | QProgressBar 속성 | — |
| <b>ex16_line/</b> | 9 | 구분선 | — |
| <b>ex17_button_props/</b> | 10 | QPushButton의 속성 | — |
| <b>ex18_button_signals/</b> | 10 | QPushButton의 시그널 | — |
| <b>ex19_counter/</b> | 33 | 종합 실습: 목표 달성 카운터 | — |
| <b>ex20_checkbox/</b> | 11 | QCheckBox 시그널과 메서드 | — |
| <b>ex21_buttongroup/</b> | 11 | 시그널의 그룹 관리 (QButtonGroup) | — |
| <b>ex22_findchildren/</b> | 11 | QCheckBox 활용 2 (findChildren) | — |
| <b>ex23_radio_problem/</b> | 12 | 문제가 있는 라디오 버튼 UI | — |
| <b>ex24_radio_group/</b> | 12 | 해결책 1: 버튼 그룹 | — |
| <b>ex25_radio_container/</b> | 12 | 해결책 2: 컨테이너 | — |
| <b>ex26_containers/</b> | 13 | 다양한 Container | — |
| <b>ex27_layouts/</b> | 14 | Layouts 활용 | — |
| <b>ex28_sizepolicy/</b> | 14 | sizePolicy 비교 | — |
| <b>ex29_splitter/</b> | 14 | MainWindow layout과 Splitter | — |
| <b>ex30_spacer/</b> | 14 | Spacer | — |
| <b>ex31_calculator/</b> | 15 | 실습: 계산기 | — |
| <b>ex32_lineedit/</b> | 16 | QLineEdit의 특성 | — |
| <b>ex33_validator/</b> | 16 | InputMask와 Validator | — |
| <b>ex34_combobox/</b> | 17 | QComboBox 시그널 | — |
| <b>ex35_spinbox/</b> | 18 | QSpinBox, QDoubleSpinBox | — |
| <b>ex36_slider_lcd/</b> | 19 | Slider와 Dial의 값 표시 | — |
| <b>ex37_rgb/</b> | 19 | R, G, B 색상 혼합 | — |
| <b>ex38_menu/</b> | 20 | Note Pad의 메뉴 | — |
| <b>ex39_statusbar/</b> | 21 | QStatusBar 연습 | — |
| <b>ex40_toolbar/</b> | 22 | 메뉴 + 툴 바 | — |
| <b>ex41_filedialog/</b> | 23 | QFileDialog의 메서드 | — |
| <b>ex42_imageviewer/</b> | 23 | 실습: 이미지 뷰어 | images 폴더 (포함) |
| <b>ex43_messagebox/</b> | 24 | QMessageBox의 두 가지 사용법 | — |
| <b>ex44_login/</b> | 24 | 실습: 로그인 창 | — |
| <b>ex45_dialog_modal/</b> | 25 | exec, open, show의 차이 | main_wnd.ui, dialog.ui (포함) |
| <b>ex46_dialog_data/</b> | 26 | Dialog와 데이터 교환 | main_wnd.ui, dialog.ui (포함) |
| <b>ex47_user_signal/</b> | 27 | 사용자 정의 시그널 | main_wnd.ui, dialog.ui (포함) |
| <b>ex48_event_handler/</b> | 28 | 마우스·키보드·창 닫기 event handler | — |
| <b>ex49_event_filter/</b> | 29 | event filter (Insert 키, 클릭 차단) | — |
| <b>ex50_subclass_button/</b> | 30 | subclassing — 색이 바뀌는 버튼 (문제가 있는 버전) | myButton.py (포함) |
| <b>ex51_subclass_fixed/</b> | 30 | subclassing — 기본 handler 호출 | myButton.py (포함) |
| <b>ex52_thread_led/</b> | 31 | QThread로 1초마다 깜빡이는 LED | mythread.py (포함) |
| <b>ex53_camera/</b> | 32 | 스레드를 활용한 카메라 | Thread.py (포함), opencv-python, 카메라 |
| <b>make_images.py</b> | 부록 | 실습용 그림 만들기 | — |

ex01\~ex07은 파일 하나가 예제 하나이고, <b>ex08부터는 폴더 하나가 예제 하나</b>입니다. 폴더 안에는 `Main.py`와 `gui.ui`가 들어 있으며, 그 폴더에서 `python Main.py`로 실행합니다(3.7절). 표의 '—'는 그 밖에 준비할 것이 없다는 뜻입니다. 모든 예제는 PyQt 5.15에서 실행해 확인했습니다.

## 부록 C. 확인 문제의 답

1. 반드시 하나. 다른 UI object(Widget)를 만들기 전에 가장 먼저 만든다. (2.3절)
2. Label의 부모 Widget. Label은 w 안에 그려진다. w를 빼면 부모가 없으므로 Label이 독립된 창(Top-level widget)이 된다. (2.2, 2.4절)
3. x = 100, y = 200, 너비 = 300, 높이 = 400. 단위는 pixel. (2.2절)
4. `self.lblName.setText('홍길동')` (3.3, 4.4절)
5. 방법 2, `uic.loadUiType()`으로 .ui 파일을 직접 쓰는 방법. (3.6절)
6. 슬롯 이름 뒤에 괄호를 붙였다. `self.btnOk.clicked.connect(self.on_ok)`가 맞다. (4.6절)
7. pixmap 속성 대신 styleSheet의 `image`(와 `image-position`)로 그림을 넣는다. (6.8절)
8. `':/icon/images/a.png'` (6.7절)
9. 자릿수. 기본 5자리이므로 `setDigitCount(6)` 이상으로 늘린다. (7.6절)
10. minimum과 maximum을 모두 0으로 한다. `setRange(0, 0)` (8.1절)
11. pressed → released → clicked (10.4절)
12. ① `toggled(bool)`이나 `clicked(bool)`이 전달하는 값을 슬롯의 인자로 받는다. ② 슬롯 안에서 `버튼.isChecked()`를 부른다. (10.2, 10.4절)
13. `toggled`는 True/False가 바뀔 때만 발생하는데, 상태 1과 2는 둘 다 True이기 때문이다. (11.5절)
14. 버튼 그룹의 exclusive 속성을 끈다. `setExclusive(False)` (11.6절)
15. ① 학년 버튼과 성별 버튼을 각각 다른 버튼 그룹으로 관리한다. ② 서로 다른 컨테이너(Group Box 등)에 배치한다. (12.3절)
16. Stacked Widget에는 사용자가 페이지를 바꿀 탭이 없다. 다른 Widget(목록, 콤보 박스 등)과 연동해 `setCurrentIndex()`로 바꾼다. (13.6절)
17. 윈도우 크기가 바뀌어도 widget은 그대로이다 / 해상도가 다른 화면에서 모양이 달라질 수 있다 / 다시 디자인하기 어렵다 — 이 중 두 가지. (14.1절)
18. 버튼의 수직 sizePolicy 기본값이 Fixed이기 때문이다. 수직 정책을 Expanding으로 바꾼다. (14.4, 14.5절)
19. 버튼의 왼쪽에만 넣는다. Designer에서 Horizontal Spacer를 버튼 왼쪽에 놓고 함께 수평으로 배치한다. (14.6절)
20. `textChanged`는 내용이 바뀌면 항상(`setText()` 포함), `textEdited`는 사용자가 직접 고칠 때만 발생한다. (16.2, 16.5절)
21. `text()`. `displayText()`는 화면에 보이는 mask 글자를 돌려준다. (16.5절)
22. Validator(`QIntValidator(0, 100)`). InputMask는 글자의 종류와 자릿수만 판단할 수 있고 값의 범위는 표현하지 못한다. (16.7절)
23. `activated`. 선택이 바뀌지 않았으므로 `currentIndexChanged`는 발생하지 않는다. (17.2, 17.5절)
24. `slider.valueChanged.connect(lcd.display)` (19.3절)
25. action의 `triggered`에 한 번만 연결한다. 메뉴와 툴 바가 같은 action을 함께 쓰기 때문이다. (22.5절)
26. `self.statusbar.showMessage('저장했습니다', 2000)` (21.2절)
27. (파일 경로, 선택한 필터) 모양의 tuple. 취소하면 경로(첫 번째 값)가 빈 문자열이다. (23.3절)
28. `r = QMessageBox.question(self, '확인', '삭제할까요?', QMessageBox.Yes | QMessageBox.No)` 다음에 `if r == QMessageBox.Yes: print('삭제')` (24.3절)
29. `exec()`는 Dialog가 닫힌 뒤에 다음 줄이 실행되고, `show()`는 Dialog가 뜨자마자 다음 줄이 실행된다. (25.2절)
30. pyqtSignal은 클래스 변수로 만들어야 `connect`와 `emit`을 쓸 수 있는 시그널이 된다. instance 변수로 만들면 `connect`가 없다는 오류가 난다. (27.6절)
31. Event는 마우스·키보드 같은 외부 요인으로 생겨 event loop를 거쳐 오고, event handler를 재정의해서 받는다. 시그널은 객체 사이의 통신을 위해 객체가 방출하며, `connect()`로 슬롯을 연결해서 받는다. (28.3절)
32. Label은 마우스 Event를 처리하지 않고 ignore하므로 Event가 부모 Widget으로 전파되어 Form까지 왔다. (28.2, 28.7절)
33. True는 Event 처리를 중지시켜 대상 Widget이 그 Event를 받지 못하게 하고, False는 Event를 대상 Widget에 그대로 전달한다. (29.2절)
34. 오버라이딩한 handler 안에서 `QPushButton.mousePressEvent(self, event)`처럼 기본 handler를 부른다. `mouseReleaseEvent`도 같다. (30.4절)
35. `run()`을 직접 부르면 새 스레드가 만들어지지 않고 메인 스레드에서 실행되어 화면이 멈춘다. `start()`가 새 스레드를 만들어 그 안에서 `run()`을 실행한다. (31.2, 31.7절)
36. 스레드에 사용자 정의 시그널을 만들어 `emit(글자)`하고, Main Window에서 그 시그널을 Label을 바꾸는 슬롯에 연결한다. Widget은 메인 스레드에서만 다룬다. (31.3절)
37. BGR 배열 → `cv2.cvtColor`로 RGB → `QImage(…).copy()` → `scaled()` → 시그널로 전달 → `QPixmap.fromImage()` → `setPixmap()` (32.5절)

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 34장](ch34_summary.md)
