# PyQt 입문 교재

PyQt를 처음 배우는 사람이 <b>앞에서부터 순서대로</b> 읽으며 코드를 직접 입력해 보도록 만든 학습용 교재입니다. Hello World부터 Qt Designer, 시그널/슬롯, 각종 Widget과 Layout, 메뉴 · 상태 바 · 툴 바, Dialog, Event, 스레드, 카메라까지 다룹니다.

- 예제 코드 기준: <b>Python 3 · PyQt5</b> (모든 예제는 PyQt 5.15에서 실행해 확인했습니다)
- 전 과정을 줄인 복습용 요약: <b>[SUMMARY.md](SUMMARY.md)</b>
- 예제 파일: <b>[examples/](examples)</b> (ex01 \~ ex53)

## 목차

| 주제 | 장 | 예제 |
|---|---|---|
| <b>01. Hello World</b> | [1장 GUI와 PyQt 이해하기](chapters/ch01_gui-and-pyqt.md) |   |
|   | [2장 첫 프로그램 Hello World](chapters/ch02_hello-world.md) | [ex01](examples/ex01_hello.py), [ex02](examples/ex02_mainwindow.py) |
| <b>02. Qt Designer</b> | [3장 Qt Designer로 화면 만들기](chapters/ch03_qt-designer.md) | [ex03](examples/ex03_ui_to_py.py), [ex04](examples/ex04_loaduitype.py), [ex05](examples/ex05_os_system.py), [ex05b](examples/ex05b_main_template) |
| <b>03. 시그널 · 슬롯</b> | [4장 시그널과 슬롯](chapters/ch04_signal-slot.md) | [ex06](examples/ex06_clear_ui.py), [ex06](examples/ex06_clear_code.py), [ex07](examples/ex07_user_slot_ui.py), [ex07](examples/ex07_user_slot_code.py), [ex08](examples/ex08_types) |
| <b>04. Display Widget</b> | [5장 QWidget의 공통 속성과 styleSheet](chapters/ch05_qwidget-stylesheet.md) | [ex09](examples/ex09_qwidget_props) |
|   | [6장 QLabel — 글자와 그림을 보여 주는 Widget](chapters/ch06_qlabel.md) | [ex10](examples/ex10_label_props), [ex11](examples/ex11_pixmap), [ex11b](examples/ex11b_pixmap_scaled), [ex12](examples/ex12_resource), [ex13](examples/ex13_label_bg) |
|   | [7장 QLCDNumber — 전자시계처럼 숫자를 보여 주는 Widget](chapters/ch07_qlcdnumber.md) | [ex14](examples/ex14_lcd) |
|   | [8장 QProgressBar — 진행률을 보여 주는 Widget](chapters/ch08_qprogressbar.md) | [ex15](examples/ex15_progress) |
|   | [9장 Line — 구분선을 그리는 Widget](chapters/ch09_line.md) | [ex16](examples/ex16_line) |
| <b>05. Button · Container</b> | [10장 QPushButton — 명령을 내리는 버튼](chapters/ch10_qpushbutton.md) | [ex17](examples/ex17_button_props), [ex18](examples/ex18_button_signals) |
|   | [11장 QCheckBox — 선택/비선택을 표시하는 버튼](chapters/ch11_qcheckbox.md) | [ex20](examples/ex20_checkbox), [ex21](examples/ex21_buttongroup), [ex22](examples/ex22_findchildren) |
|   | [12장 QRadioButton — 여러 개 중 하나만 고르는 버튼](chapters/ch12_qradiobutton.md) | [ex23](examples/ex23_radio_problem), [ex24](examples/ex24_radio_group), [ex25](examples/ex25_radio_container) |
|   | [13장 Container — 다른 Widget을 담는 Widget](chapters/ch13_container.md) | [ex26](examples/ex26_containers) |
| <b>06. Layout Widget</b> | [14장 Layout — Widget을 자동으로 배치하기](chapters/ch14_layout.md) | [ex27](examples/ex27_layouts), [ex28](examples/ex28_sizepolicy), [ex29](examples/ex29_splitter), [ex30](examples/ex30_spacer) |
|   | [15장 실습 — 계산기 만들기](chapters/ch15_calculator.md) | [ex31](examples/ex31_calculator) |
| <b>07. Input Widget</b> | [16장 QLineEdit — 한 줄 입력 칸](chapters/ch16_qlineedit.md) | [ex32](examples/ex32_lineedit), [ex33](examples/ex33_validator) |
|   | [17장 QComboBox — 목록에서 하나 고르기](chapters/ch17_qcombobox.md) | [ex34](examples/ex34_combobox) |
|   | [18장 QSpinBox, QDoubleSpinBox — 숫자 입력 칸](chapters/ch18_qspinbox.md) | [ex35](examples/ex35_spinbox) |
|   | [19장 QSlider, QDial, QScrollBar — 밀거나 돌려서 값 고르기](chapters/ch19_slider-dial-scrollbar.md) | [ex36](examples/ex36_slider_lcd), [ex37](examples/ex37_rgb) |
| <b>08. MenuBar · StatusBar · ToolBar</b> | [20장 메뉴 — QMenuBar, QMenu, QAction](chapters/ch20_menu.md) | [ex38](examples/ex38_menu) |
|   | [21장 QStatusBar — 창 아래의 상태 표시줄](chapters/ch21_qstatusbar.md) | [ex39](examples/ex39_statusbar) |
|   | [22장 QToolBar — 자주 쓰는 명령을 모아 둔 도구 모음](chapters/ch22_qtoolbar.md) | [ex40](examples/ex40_toolbar) |
| <b>09. Dialog</b> | [23장 Dialog와 QFileDialog — 파일을 고르는 창](chapters/ch23_qfiledialog.md) | [ex41](examples/ex41_filedialog), [ex42](examples/ex42_imageviewer) |
|   | [24장 QMessageBox — 알리고 물어보는 창](chapters/ch24_qmessagebox.md) | [ex43](examples/ex43_messagebox), [ex44](examples/ex44_login) |
| <b>10. User Dialog</b> | [25장 QDialog — 내가 만드는 Dialog](chapters/ch25_qdialog.md) | [ex45](examples/ex45_dialog_modal) |
|   | [26장 Dialog와 데이터 주고받기](chapters/ch26_dialog-data.md) | [ex46](examples/ex46_dialog_data) |
|   | [27장 사용자 정의 시그널 — pyqtSignal](chapters/ch27_pyqtsignal.md) | [ex47](examples/ex47_user_signal) |
| <b>11. Event System · Subclassing</b> | [28장 Event System — 이벤트와 Event Handler](chapters/ch28_event-handler.md) | [ex48](examples/ex48_event_handler) |
|   | [29장 Event Filter — 다른 Widget의 Event 가로채기](chapters/ch29_event-filter.md) | [ex49](examples/ex49_event_filter) |
|   | [30장 Subclassing과 Widget 승격 — 나만의 Widget 만들기](chapters/ch30_subclassing.md) | [ex50](examples/ex50_subclass_button), [ex51](examples/ex51_subclass_fixed) |
| <b>12. Thread</b> | [31장 QThread — 화면을 멈추지 않고 일하기](chapters/ch31_qthread.md) | [ex52](examples/ex52_thread_led) |
| <b>13. Camera</b> | [32장 카메라 — 스레드로 영상을 화면에 표시하기](chapters/ch32_camera.md) | [ex53](examples/ex53_camera) |
| <b>14. 종합 실습과 정리</b> | [33장 종합 실습 — 목표 달성 카운터](chapters/ch33_counter-project.md) | [ex19](examples/ex19_counter) |
|   | [34장 핵심 정리](chapters/ch34_summary.md) |   |
|   | [부록 그림 준비 · 예제 파일 목록 · 확인 문제의 답](chapters/appendix.md) |   |

## 각 장의 구성

Widget을 다루는 장은 대부분 같은 순서로 되어 있어, 필요한 Widget만 골라 볼 수도 있습니다.

| 순서 | 항목 | 내용 |
|---|---|---|
| ① | 역할과 사용 목적 | 이 Widget이 무엇이고 언제 쓰는지 |
| ② | 주요 속성과 함수 | 속성 표와, 코드에서 그 속성을 바꾸는 함수 |
| ③ | 코드 예제 | Designer로 만드는 화면의 구성표(`gui.ui`)와 그대로 실행할 수 있는 `Main.py` 전체 코드 |
| ④ | 코드 해설 | 줄 번호를 따라가며 한 부분씩 설명 |
| ⑤ | 실행 결과 | 실제로 실행해서 얻은 화면과 터미널 출력 |
| ⑥ | 자주 하는 실수 | 오류 메시지와 원인, 고치는 방법 |

> [!NOTE]
> <b>줄 번호에 대하여</b>
>
> 코드 해설 표의 "줄"은 예제 파일의 줄 번호입니다. 본문의 코드 블록에는 줄 번호가 보이지 않으므로, 코드 위의 📄 파일 링크를 열어 GitHub의 줄 번호와 함께 보면 편합니다.

## 예제 실행 방법

```bash
pip install PyQt5
```

- <b>ex01 \~ ex07</b>: 파일 하나가 예제 하나입니다. `examples` 폴더에서 `python ex01_hello.py`처럼 실행합니다. `ex03`은 먼저 `python -m PyQt5.uic.pyuic -x gui.ui -o gui.py`로 변환합니다(3장 3.5절).
- <b>ex05b, ex08 \~ ex53</b>: 폴더 하나가 예제 하나입니다(`gui.ui` + `Main.py`). 그 폴더로 이동한 뒤 `python Main.py`로 실행합니다(3장 3.7절). 실행하면 `gui.py`가 자동으로 만들어집니다.
- `ex12_resource`, `ex13_label_bg`는 그 폴더에서 먼저 한 번 `pyrcc5 res.qrc -o res_rc.py`를 실행합니다(6장 6.7절).
- `ex45` \~ `ex47`은 화면 파일이 두 개입니다(`main_wnd.ui` + `dialog.ui`).
- `ex53_camera`는 `pip install opencv-python`과 카메라가 연결된 Windows PC가 필요합니다(32장).

## 저장소 구조

```text
.
├─ README.md          ← 이 문서 (목차)
├─ SUMMARY.md         ← 전 과정 핵심 요약
├─ chapters/          ← 장별 본문 (ch01 ~ ch34, appendix)
├─ images/            ← 본문에 쓰인 실행 화면과 그림
└─ examples/          ← 예제 코드 (ex01 ~ ex53)
```

## 알아 둘 점

- 실행 화면은 Qt의 기본 모양(Fusion 스타일)으로 캡처한 것이어서, Windows · macOS에서는 버튼이나 창틀의 모양이 조금 다르게 보일 수 있습니다. 동작은 같습니다.
- 32장의 카메라 예제는 실제 카메라 대신 시험용 영상을 넣어 실행해 확인했습니다. 실제 카메라로 여는 부분은 각자의 PC에서 확인해 주세요.
- `.ui` 파일은 이 교재에서 새로 만든 것으로, 본문의 화면 구성표대로 Qt Designer에서 직접 만들어도 됩니다.
