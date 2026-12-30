# PyQt 핵심 요약 — 총정리

[📚 목차로 돌아가기](README.md)

수업에서 배운 13개 주제를 복습용으로 줄인 요약입니다. 자세한 설명과 전체 예제는 [각 장](README.md#목차)을 보세요. 제목 옆의 〔교재 ○장〕은 자세한 설명이 있는 장입니다.

## 1부 전체 지도 — PyQt 과정 한눈에 보기

### 1.1 배운 것의 큰 그림

PyQt 프로그램은 결국 세 가지 질문에 답하는 것입니다. <b>무엇을 보여 줄까(Widget과 Layout)</b>, <b>언제 반응할까(시그널과 Event)</b>, <b>무엇을 할까(슬롯)</b>. 13개 주제는 이 세 가지를 차례로 넓혀 간 것입니다.

<p align="center">
<img src="images/fig10.png" width="810" alt="13개 주제를 다섯 단계로 묶은 그림">
<br><sub>13개 주제를 다섯 단계로 묶은 그림</sub>
</p>

### 1.2 주제별 핵심 한 줄

| 장 | 꼭 기억할 것 |
|---|---|
| <b>1. GUI와 PyQt</b> | GUI는 그래픽 요소를 쓰는 UI. PyQt는 Qt를 Python에서 쓰게 해 주는 도구. Widget은 QtWidgets 모듈에 있다. |
| <b>2. Hello World</b> | QApplication 생성 → UI 구성과 `show()` → `app.exec_()`. 부모 없는 Widget은 창, 부모 있는 Widget은 부모 안에 그려진다. geometry = (x, y, 너비, 높이). |
| <b>3. Qt Designer</b> | 화면을 마우스로 그려 .ui로 저장. objectName이 코드의 변수 이름. 적용 방법 3가지(pyuic 변환 / loadUiType / os.system). 공식: 다중 상속 → `super().__init__()` → `self.setupUi(self)`. |
| <b>4. 시그널/슬롯</b> | `송신자.시그널.connect(수신자.슬롯)`. 슬롯에는 괄호를 붙이지 않는다. 슬롯은 Qt가 제공하는 것 또는 내가 만든 메서드. |
| <b>5. 공통 속성</b> | enabled, geometry, minimumSize, maximumSize, focusPolicy, statusTip, styleSheet. 코드에서는 `set속성이름()`. |
| <b>6. QLabel</b> | 글자는 `setText`, 그림은 `setPixmap(QPixmap(…))`. 리소스 경로는 `:/접두사/경로`. 글자와 그림을 함께 보이려면 styleSheet의 image. |
| <b>7. QLCDNumber</b> | `display(값)`. 자릿수는 digitCount, 진법은 mode. |
| <b>8. QProgressBar</b> | `setRange(최소, 최대)`와 `setValue(값)`. 최소 = 최대 = 0이면 busy 표시. |
| <b>9. Line</b> | 구분선. 코드에서는 QFrame + `setFrameShape(QFrame.HLine / VLine)`. |
| <b>10. QPushButton</b> | 시그널 clicked(bool), pressed(), released(), toggled(bool). checkable이면 toggle 버튼. |
| <b>11. QCheckBox</b> | 각각 선택/해제. tristate를 쓰면 `stateChanged`+`checkState()`, 안 쓰면 `toggled`+`isChecked()`. QButtonGroup으로 시그널을 한 번에, `findChildren()`으로 한꺼번에 찾기. |
| <b>12. QRadioButton</b> | 같은 부모 안에서 하나만 선택(autoExclusive). 질문이 여러 개면 버튼 그룹이나 컨테이너로 나눈다. |
| <b>13. Container</b> | Group Box·Frame(묶음), Tool Box·Tab Widget·Stacked Widget(여러 페이지), Scroll Area(스크롤). 페이지 번호는 0부터, `setCurrentIndex()`. |
| <b>14. Layout</b> | 좌표 대신 규칙으로 배치. QHBoxLayout, QVBoxLayout, QGridLayout, QFormLayout, QSplitter. 크기는 sizeHint와 sizePolicy로 정해진다. Layout과 Spacer는 Designer에서 만든다. |
| <b>15. 계산기 실습</b> | 격자 배치 + 버튼 그룹 + `eval()` + `try ~ except`. |
| <b>16. QLineEdit</b> | `text()`로 읽고 `setText()`로 쓴다(문자열). textChanged / textEdited / returnPressed / editingFinished. InputMask는 형태, Validator는 범위·규칙. |
| <b>17. QComboBox</b> | `addItems()`, `currentIndex()`, `currentText()`. 시그널은 `['QString']`/`['int']`로 고른다. |
| <b>18. QSpinBox</b> | 숫자 입력. `setRange()` 먼저, `value()`로 읽는다. 실수는 QDoubleSpinBox. |
| <b>19. Slider·Dial·ScrollBar</b> | 범위 안의 정수 고르기. `valueChanged(int)`를 `display` 같은 슬롯에 직접 연결. |
| <b>20. 메뉴</b> | QMenuBar &gt; QMenu &gt; QAction. 항목의 동작은 `action.triggered.connect(슬롯)`, 체크 항목은 `toggled(bool)`. |
| <b>21. QStatusBar</b> | `showMessage(글자, ms)`는 잠깐, `addWidget()`은 왼쪽, `addPermanentWidget()`은 오른쪽에 항상. |
| <b>22. QToolBar</b> | 메뉴와 같은 action을 올려놓는다. 연결은 action에 한 번만. Widget은 `addWidget()`. |
| <b>23. QFileDialog</b> | `getOpenFileName(self, 제목, 폴더, 필터)` → (경로, 필터). 취소하면 경로가 빈 문자열. |
| <b>24. QMessageBox</b> | `information / question / warning / critical(self, 제목, 메시지, 버튼)`. 결과는 `QMessageBox.Yes` 같은 상수와 비교. |
| <b>25. QDialog</b> | `class 이름(QDialog, Ui_Dialog)`. `exec()`는 닫힐 때까지 기다리고, `open()`·`show()`는 바로 돌아온다. accept / reject / done. |
| <b>26. 데이터 교환</b> | 줄 때는 `__init__`의 인자로, 받을 때는 `get…()` 메서드로. 슬롯에 값을 넘길 때는 `lambda`. |
| <b>27. 사용자 정의 시그널</b> | 클래스 변수로 `이름 = pyqtSignal(type)`, `emit(값)`으로 발생, `connect(슬롯)`으로 연결. |
| <b>28. Event Handler</b> | Event는 event queue → event loop → `event()` → handler 순으로 전달된다. `mousePressEvent(self, event)` 등을 재정의해 처리. ignore된 Event는 부모로 전파. |
| <b>29. Event Filter</b> | `대상.installEventFilter(self)` + `eventFilter(self, obj, event)`. True는 Event를 막고, False는 통과시킨다. |
| <b>30. Subclassing</b> | `class myButton(QPushButton)`. handler를 오버라이딩하면 기본 handler도 불러 준다. Designer에서는 '다음으로 승격…'. |
| <b>31. QThread</b> | `run()`을 재구현하고 `start()`로 시작. 작업 스레드는 Widget을 건드리지 않고 시그널을 `emit()`. 닫을 때 `stop()` + `wait()`. |
| <b>32. 카메라</b> | `cv2.VideoCapture` → `read()` → BGR→RGB → `QImage(…).copy()` → 시그널 → `QPixmap.fromImage()` → `setPixmap()`. |

### 1.3 꼭 외워 둘 열 가지

1. <b>실행 순서</b>: `QApplication` 생성 → 창 만들고 `show()` → `app.exec_()`.
2. <b>Form의 공식</b>: `class Form(QMainWindow, Ui_MainWindow)` → `super().__init__()` → `self.setupUi(self)`.
3. <b>objectName이 곧 변수 이름</b>: Designer의 `btnOk`는 코드에서 `self.btnOk`.
4. <b>연결</b>: `송신자.시그널.connect(슬롯)`. 슬롯 이름 뒤에 괄호를 붙이지 않는다.
5. <b>값 읽기/쓰기</b>: 글자는 `text()`/`setText()`, 숫자는 `value()`/`setValue()`, 선택은 `isChecked()`/`setChecked()`.
6. <b>배치는 Layout으로</b>: 창(centralwidget)에 Layout을 지정해야 창 크기를 따라 늘어난다.
7. <b>명령은 QAction에</b>: 메뉴와 툴 바가 같은 action을 쓰고, 연결은 `action.triggered`에 한 번만.
8. <b>Dialog</b>: `exec()`는 닫힐 때까지 기다리고 결과를 돌려준다. 값은 생성자로 주고 `get…()`이나 시그널로 받는다.
9. <b>Event</b>: 시그널이 없는 동작은 event handler를 재정의하거나 event filter로 가로챈다.
10. <b>스레드</b>: 오래 걸리는 일은 `QThread.run()`에서 하고, 화면은 시그널을 받은 슬롯에서 바꾼다.

## 2부 프로그램의 뼈대

### 2.1 실행 흐름 <sub>〔교재 1\~2장〕</sub>

| 순서 | 코드 | 뜻 |
|---|---|---|
| ① | `app = QApplication(sys.argv)` | 프로그램 전체를 관리하는 객체. <b>딱 하나</b>, Widget보다 <b>먼저</b> 만든다 |
| ② | `w = Form()` / `w.show()` | 창을 만들고 화면에 보이게 한다. 부모 없는 Widget은 창이 된다 |
| ③ | `sys.exit(app.exec_())` | event loop 시작. 창이 닫힐 때까지 Event를 기다리며 처리한다 |

### 2.2 Main.py의 틀 <sub>〔교재 3장 3.7절〕</sub>

```python
import sys, subprocess
from PyQt5.QtWidgets import *

GUI_FILE_NAME = 'gui'
subprocess.run([                      # ① gui.ui → gui.py 로 변환 (실행할 때마다)
    sys.executable,
    '-m', 'PyQt5.uic.pyuic',
    '-x', f'{GUI_FILE_NAME}.ui',
    '-o', f'{GUI_FILE_NAME}.py'
])
from gui import Ui_MainWindow         # ② 변환된 화면 클래스 가져오기


class Form(QMainWindow, Ui_MainWindow):     # ③ 다중 상속
    def __init__(self):
        super().__init__()                  # ④ 상위 클래스 초기화 (반드시 첫 줄)
        self.setupUi(self)                  # ⑤ 화면 구성 → 이 줄 다음부터 self.objectName 사용 가능
        # ⑥ 처음 값 설정, 시그널.connect(슬롯)

    # ⑦ 슬롯(메서드)들


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 경우 | 달라지는 점 |
|---|---|
| <b>창이 두 개 (Dialog 추가)</b> | 변환을 두 번(`main_wnd.ui`, `dialog.ui`), import도 두 번(`Ui_MainWindow`, `Ui_Dialog`), 클래스도 두 개(`Form`, `dlgForm(QDialog, Ui_Dialog)`) |
| <b>내가 만든 Widget</b> | `myButton.py`처럼 별도 파일. Designer에서 승격해 두면 gui.py가 알아서 import한다 |
| <b>스레드</b> | `mythread.py`처럼 별도 파일. Main.py에서 `from mythread import MyThread` |

> [!WARNING]
> <b>주의 — 실행 위치와 gui.py</b>
>
> Main.py가 있는 <b>폴더에서</b> 실행해야 `gui.ui`를 찾습니다. `gui.py`는 실행할 때마다 새로 만들어지므로 <b>직접 고치지 않습니다</b>. 화면은 Designer에서, 동작은 Main.py에서 고칩니다.

### 2.3 Designer 작업 순서 <sub>〔교재 3장〕</sub>

1. 새 폼 → <b>Main Window</b>(또는 Dialog)를 고른다.
2. Widget 상자에서 끌어다 놓는다.
3. 객체 탐색기·속성 편집기에서 <b>objectName</b>을 정한다. 코드에서 쓸 것만 이름을 바꿔도 된다.
4. 나머지 속성(text, 크기, 정렬 등)을 정한다.
5. Layout을 지정한다(빈 곳 오른쪽 클릭 → 배치).
6. `gui.ui`로 Main.py와 같은 폴더에 저장한다.

| 종류 | 접두사 | 예 | 종류 | 접두사 | 예 |
|---|---|---|---|---|---|
| QLabel | lbl | lblName | QLineEdit | lin / edit | linID, editName |
| QPushButton | btn | btnOk | QComboBox | cmb | cmbOwner |
| QCheckBox | chk | chkPython | QLCDNumber | lcd | lcdCount |
| QRadioButton | rdo | rdoMale | QAction | action | actionNew |

접두사는 규칙이 아니라 습관입니다. 이름만 보고 종류를 알 수 있게 하려는 것이며, 수업 코드의 이름을 따랐습니다.

## 3부 시그널과 슬롯

### 3.1 기본 문법 <sub>〔교재 4장〕</sub>

```python
송신자.시그널.connect(슬롯)

self.btnOk.clicked.connect(self.on_ok)          # 내가 만든 슬롯
self.btnClear.clicked.connect(self.lblMsg.clear)  # Qt 가 제공하는 슬롯
```

- <b>시그널</b>: "무슨 일이 일어났다"는 알림. Widget마다 정해져 있다(`clicked`, `valueChanged` 등).
- <b>슬롯</b>: 시그널이 오면 실행될 함수. Qt가 제공하는 것(`clear`, `close`, `display`, `setValue` 등)이나 내가 만든 메서드.
- 시그널 하나에 슬롯을 여러 개 연결할 수 있고, 연결한 순서대로 실행된다.

### 3.2 연결의 네 가지 모양

| 모양 | 코드 | 쓰는 때 |
|---|---|---|
| <b>① Qt 슬롯에 직접</b> | `self.slider.valueChanged.connect(self.lcd.display)` | 시그널의 값을 그대로 넘기면 될 때. 슬롯을 만들 필요가 없다 |
| <b>② 내 슬롯</b> | `self.btnOk.clicked.connect(self.on_ok)` | 가장 흔한 경우 |
| <b>③ lambda</b> | `self.btn.clicked.connect(lambda: self.show_msg('안녕'))` | 슬롯에 <b>내가 정한 값</b>을 넘기고 싶을 때 |
| <b>④ 사용자 정의 시그널</b> | `sig = pyqtSignal(int)` … `self.sig.emit(3)` | 내 객체가 다른 객체에 알릴 때(Dialog → Main, 스레드 → Main) |

### 3.3 가장 많이 틀리는 곳 — 괄호

`connect()`에는 <b>함수 자체(함수 객체)</b>를 넘겨야 합니다. 이름 뒤에 괄호를 붙이면 그 자리에서 함수가 실행되고, 그 <b>리턴 값</b>이 넘어갑니다.

| 코드 | 실제로 일어나는 일 |
|---|---|
| `connect(self.on_ok)` | 함수 객체를 넘긴다 → 나중에 시그널이 오면 실행된다 <b>(맞음)</b> |
| `connect(self.on_ok())` | 지금 실행하고 리턴 값(None)을 넘긴다 → `TypeError: argument 1 has unexpected type 'NoneType'` |
| `connect(lambda: self.on_ok(3))` | `lambda`가 "나중에 `self.on_ok(3)`을 실행하는 이름 없는 함수 객체"를 만들어 넘긴다 <b>(맞음)</b> |

```python
f = lambda: print('호출됨')     # 이 줄에서는 아무것도 출력되지 않는다 (함수 객체만 만들어진다)
print(f)                        # <function <lambda> at 0x...>
f()                             # 호출됨   ← 괄호를 붙여야 실행된다
```

그래서 Dialog가 닫힐 때 값을 가져오는 다음 코드에는 `lambda`가 필요합니다. `accepted` 시그널은 값을 하나도 보내지 않는데 `print_info`는 값 하나를 받아야 하므로, 그 사이를 lambda가 이어 줍니다.

```python
dlg.accepted.connect(lambda: self.print_info(dlg.getInfo()))
```

### 3.4 시그널이 보내는 값 받기

| 시그널 | 슬롯의 모양 | 받는 값 |
|---|---|---|
| `clicked(bool)` | `def f(self):` 또는 `def f(self, checked):` | 눌림 상태. 필요 없으면 안 받아도 된다 |
| `toggled(bool)` | `def f(self, checked):` | True / False |
| `valueChanged(int)` | `def f(self, value):` | 바뀐 값 |
| `textChanged(str)` | `def f(self, text):` | 바뀐 글자 |
| `currentIndexChanged(int)` | `def f(self, index):` | 고른 항목의 번호 |
| `triggered(bool)` (QAction) | `def f(self):` | 체크 상태 |
| 사용자 시그널 `pyqtSignal(tuple)` | `def f(self, tinfo):` | `emit()`에 넣은 값 |

### 3.5 연결은 .ui 파일 안에도 있을 수 있다

Designer의 <b>Dialog with Buttons</b> 템플릿으로 만든 Dialog는 Button Box의 연결 두 개가 `.ui`에 미리 들어 있습니다. Main.py에 `connect`가 없어도 OK를 누르면 Dialog가 닫히는 이유입니다. 변환된 파이썬 파일의 `setupUi()` 안에 다음 두 줄이 있습니다.

```python
self.buttonBox.accepted.connect(Dialog.accept)
self.buttonBox.rejected.connect(Dialog.reject)
```

| Dialog를 만든 방법 | Button Box ↔ accept/reject 연결 |
|---|---|
| Dialog with Buttons Bottom / Right 템플릿 | .ui에 들어 있다 (Designer의 시그널/슬롯 편집기에서 확인) |
| Dialog without Buttons에 Button Box를 직접 올림 | 없다 → Main.py에 `self.buttonBox.accepted.connect(self.accept)`를 쓴다 |

같은 연결을 .ui와 코드 <b>양쪽에</b> 하면 슬롯이 두 번 실행되니 한 곳에만 합니다.

### 3.6 사용자 정의 시그널 <sub>〔교재 27장〕</sub>

```python
from PyQt5.QtCore import pyqtSignal

class dlgForm(QDialog, Ui_Dialog):
    user_signal = pyqtSignal(tuple)        # ① 정의 : 반드시 클래스 변수 (class 줄 바로 아래)

    def on_ok(self):
        self.user_signal.emit(self.getInfo())   # ③ 발생 : 값 하나(tuple)를 실어 보낸다

# 받는 쪽
dlg = dlgForm(self)
dlg.user_signal.connect(self.print_info)   # ② 연결 : 객체를 만든 다음에
```

## 4부 Widget 요약

### 4.1 모든 Widget의 공통 속성 <sub>〔교재 5장〕</sub>

| 속성 | 코드 | 뜻 |
|---|---|---|
| <b>enabled</b> | `setEnabled(False)` | 쓸 수 없게 막는다(흐리게 표시) |
| <b>visible</b> | `setVisible(False)`, `show()`, `hide()` | 보이기 / 숨기기 |
| <b>geometry</b> | `setGeometry(x, y, 너비, 높이)` | 위치와 크기. Layout을 쓰면 직접 정하지 않는다 |
| <b>minimumSize / maximumSize</b> | `setMinimumSize(w, h)`, `setMaximumSize(w, h)` | 줄어들거나 늘어날 수 있는 한계. 둘을 같게 하면 크기 고정 |
| <b>statusTip / toolTip</b> | `setStatusTip('…')`, `setToolTip('…')` | 마우스를 올리면 상태 바 / 말풍선에 나오는 도움말 |
| <b>styleSheet</b> | `setStyleSheet('color: red; background-color: yellow;')` | 색·글꼴·테두리 꾸미기. `속성: 값;` 형식 |

자주 쓰는 styleSheet 속성: `color`(글자색), `background-color`(배경색), `font-size: 14pt`, `font-weight: bold`, `border: 1px solid black`, `border-radius: 4px`. 빈 문자열 `''`을 넣으면 꾸밈이 사라집니다.

### 4.2 Display Widget — 보여 주기 <sub>〔교재 6\~9장〕</sub>

| Widget | 용도 | 핵심 코드 | 기억할 것 |
|---|---|---|---|
| <b>QLabel</b> | 글자, 그림 | `setText('글자')`, `text()`, `clear()`<br>`setPixmap(QPixmap('a.png'))`<br>`setAlignment(Qt.AlignCenter)` | 그림을 Label 크기에 맞추려면 `setScaledContents(True)`. QPixmap은 `QtGui`에 있다 |
| <b>QLCDNumber</b> | 숫자를 크게 | `display(값)`, `value()`<br>`setDigitCount(8)` | 자릿수가 모자라면 숫자가 제대로 안 나온다 |
| <b>QProgressBar</b> | 진행률 | `setRange(0, 100)`, `setValue(30)`, `value()` | 범위 밖의 값은 무시된다. 최소 = 최대 = 0이면 busy 표시 |
| <b>Line</b> | 구분선 | Designer의 Horizontal / Vertical Line | 실제 클래스는 QFrame |

### 4.3 Button — 누르고 고르기 <sub>〔교재 10\~12장〕</sub>

| Widget | 용도 | 핵심 코드 | 주요 시그널 |
|---|---|---|---|
| <b>QPushButton</b> | 명령 실행 | `setText()`, `setShortcut('Ctrl+P')`<br>`setCheckable(True)` → toggle 버튼, `isChecked()` | `clicked`, `pressed`, `released`, `toggled(bool)` |
| <b>QCheckBox</b> | 각각 켜고 끄기<br>(여러 개 선택) | `isChecked()`, `setChecked(True)`, `text()`<br>3상태: `setTristate(True)`, `checkState()` | `toggled(bool)`, `stateChanged(int)` |
| <b>QRadioButton</b> | 여러 개 중 하나 | `isChecked()`, `setChecked(True)`, `text()` | `toggled(bool)`, `clicked` |
| <b>QButtonGroup</b> | 버튼을 묶어 한 번에 처리 (화면에 보이지 않음) | `buttons()`, `checkedButton()`, `setExclusive(False)` | `buttonClicked`, `buttonToggled` |

- 한 번 클릭하면 시그널은 `pressed` → `released` → `clicked` 순서로 나온다. toggle 버튼은 `clicked` 앞에 `toggled`가 나온다.
- 라디오 버튼은 <b>같은 부모 안에서</b> 하나만 선택된다. 질문이 여러 개(학년, 성별)이면 Group Box 같은 컨테이너나 버튼 그룹으로 나눈다.
- 체크 박스를 버튼 그룹에 넣으면 하나만 체크된다 → `setExclusive(False)`.
- 체크된 것을 한꺼번에 찾기: `[c.text() for c in self.groupBox.findChildren(QCheckBox) if c.isChecked()]`

### 4.4 Container — 묶고 나누기 <sub>〔교재 13장〕</sub>

<table>
<tr><th>Widget</th><th>용도</th><th>핵심 코드</th></tr>
<tr><td><b>QGroupBox</b></td><td>제목이 있는 테두리로 묶기. 라디오 버튼을 질문별로 나눌 때</td><td><code>setTitle()</code>, <code>setCheckable(True)</code></td></tr>
<tr><td><b>QFrame</b></td><td>제목 없는 테두리</td><td><code>setFrameShape()</code>, <code>setFrameShadow()</code></td></tr>
<tr><td><b>QTabWidget</b></td><td>탭을 눌러 페이지 바꾸기</td><td rowspan="3"><code>setCurrentIndex(번호)</code>, <code>currentIndex()</code>, <code>count()</code><br>시그널 <code>currentChanged(int)</code><br>페이지 번호는 0부터</td></tr>
<tr><td><b>QToolBox</b></td><td>제목 줄을 눌러 접었다 펴는 페이지</td></tr>
<tr><td><b>QStackedWidget</b></td><td>페이지를 겹쳐 두고 <b>코드로</b> 바꾸기(탭이 없다)</td></tr>
<tr><td><b>QScrollArea</b></td><td>내용이 클 때 스크롤</td><td><code>setWidget()</code>, <code>setWidgetResizable(True)</code></td></tr>
</table>

### 4.5 Layout — 자동 배치 <sub>〔교재 14장〕</sub>

| Layout | 배치 방식 | Designer에서 |
|---|---|---|
| <b>QHBoxLayout</b> | 가로로 한 줄 | 수평으로 배치 |
| <b>QVBoxLayout</b> | 세로로 한 줄 | 수직으로 배치 |
| <b>QGridLayout</b> | 행과 열(표). 칸을 합칠 수 있다 | 격자형으로 배치 |
| <b>QFormLayout</b> | '이름표 : 입력 칸'이 줄줄이 | 폼 레이아웃으로 배치 |
| <b>QSplitter</b> | 경계를 끌어 크기를 나눠 갖기 | 수평/수직 스플리터로 배치 |

1. 묶을 Widget들을 선택하고 Layout을 지정한다(안쪽부터).
2. Layout끼리 다시 묶는다(Layout 안에 Layout).
3. 마지막에 <b>창의 빈 곳</b>을 오른쪽 클릭해 창 전체에 Layout을 지정한다. 이것을 해야 창을 키울 때 안의 Widget이 따라 늘어난다.
4. 남는 공간은 <b>Spacer</b>로 밀어낸다. 버튼을 오른쪽 끝에 붙이려면 그 왼쪽에 Horizontal Spacer.

| sizePolicy | 뜻 |
|---|---|
| <b>Fixed</b> | 알맞은 크기(sizeHint)로 고정 |
| <b>Preferred</b> | 알맞은 크기가 기본이지만 늘어나거나 줄어들 수 있다 |
| <b>Expanding</b> | 남는 공간을 적극적으로 차지한다 |
| <b>Minimum / Maximum</b> | 알맞은 크기가 최소 / 최대 |

버튼이 세로로 늘어나지 않는 것은 수직 sizePolicy가 Fixed이기 때문입니다. Expanding으로 바꾸면 늘어납니다.

### 4.6 Input Widget — 입력받기 <sub>〔교재 16\~19장〕</sub>

| Widget | 용도 | 핵심 코드 | 주요 시그널 |
|---|---|---|---|
| <b>QLineEdit</b> | 한 줄 글자 | `text()`, `setText()`, `clear()`<br>`setEchoMode(QLineEdit.Password)`<br>`setPlaceholderText()`, `setMaxLength()`<br>`setInputMask()`, `setValidator()` | `textChanged(str)`, `textEdited(str)`, `returnPressed()`, `editingFinished()` |
| <b>QComboBox</b> | 목록에서 하나 | `addItems(['a', 'b'])`, `currentText()`, `currentIndex()`, `setCurrentIndex()` | `currentIndexChanged`, `currentTextChanged`, `activated` |
| <b>QSpinBox<br>QDoubleSpinBox</b> | 숫자 (정수 / 실수) | `setRange(0, 1000)`, `value()`, `setValue()`, `setSingleStep()`, `setSuffix(' 개')` | `valueChanged` |
| <b>QSlider, QDial<br>QScrollBar</b> | 밀거나 돌려서 숫자 | `setRange()`, `value()`, `setValue()` | `valueChanged(int)` |
| <b>QPlainTextEdit</b> | 여러 줄 글자 | `toPlainText()`, `setPlainText()`, `setOverwriteMode()` | `textChanged()` |

- 입력 칸의 값은 <b>문자열</b>이다. 계산하려면 `int(self.linAge.text())`로 바꾸고, 빈칸이나 글자가 들어올 수 있으므로 `try ~ except`나 Validator로 대비한다.
- `textChanged`는 내용이 바뀌면 항상(코드로 `setText()`해도), `textEdited`는 사용자가 직접 고칠 때만 나온다.
- InputMask는 <b>모양</b>(자릿수, 숫자/글자), Validator는 <b>범위와 규칙</b>(`QIntValidator(0, 100)`)을 정한다.
- SpinBox·Slider는 기본 범위가 0\~99이다. `setRange()`를 `setValue()`보다 먼저 한다.
- 콤보 박스에서 같은 항목을 다시 골라도 나오는 시그널은 `activated`뿐이다.

### 4.7 값 읽기·쓰기 한눈에

| 다루는 것 | 읽기 | 쓰기 | 해당 Widget |
|---|---|---|---|
| <b>글자</b> | `text()` | `setText(글자)` | QLabel, QLineEdit, 버튼류 |
| <b>여러 줄 글자</b> | `toPlainText()` | `setPlainText(글자)` | QPlainTextEdit |
| <b>숫자</b> | `value()` | `setValue(숫자)` | QSpinBox, QSlider, QDial, QProgressBar |
| <b>숫자 표시</b> | `value()` | `display(숫자)` | QLCDNumber |
| <b>체크 여부</b> | `isChecked()` | `setChecked(True)` | QCheckBox, QRadioButton, toggle 버튼, QAction |
| <b>고른 항목</b> | `currentText()`, `currentIndex()` | `setCurrentIndex(번호)` | QComboBox |
| <b>현재 페이지</b> | `currentIndex()` | `setCurrentIndex(번호)` | QTabWidget, QToolBox, QStackedWidget |
| <b>그림</b> | `pixmap()` | `setPixmap(QPixmap)` | QLabel |

## 5부 Main Window의 구성 — 메뉴, 상태 바, 툴 바

### 5.1 QAction이 중심이다 <sub>〔교재 20\~22장〕</sub>

메뉴 항목과 툴 바 버튼은 모두 <b>QAction</b>(명령 하나)입니다. action을 하나 만들어 메뉴와 툴 바에 함께 올려놓고, 슬롯은 action에 한 번만 연결합니다.

<p align="center">
<img src="images/fig11.png" width="810" alt="어디서 눌러도 같은 action의 triggered가 나온다">
<br><sub>어디서 눌러도 같은 action의 triggered가 나온다</sub>
</p>

```python
self.actionNew.triggered.connect(self.new_file)        # 보통 항목
self.actionBold.toggled.connect(self.set_bold)         # 체크 항목 (checkable) → bool 을 받는다
self.actionExit.triggered.connect(self.close)          # Qt 슬롯에 바로
self.actionNew.setShortcut('Ctrl+N')
```

| 구성 요소 | Designer에서 | 코드 |
|---|---|---|
| <b>메뉴 바</b> | '여기에 입력'에 메뉴 이름과 항목을 입력. `&File`처럼 &amp;를 붙이면 Alt+F | 항목마다 `action이름`이 objectName으로 만들어진다 |
| <b>상태 바</b> | Main Window에 처음부터 있다 | `self.statusbar.showMessage('저장했습니다', 2000)` ← 시간은 ms<br>`addWidget(w)` 왼쪽, `addPermanentWidget(w)` 오른쪽에 항상 |
| <b>툴 바</b> | 창을 오른쪽 클릭 → 도구 모음 추가, 동작 편집기에서 action을 끌어다 놓는다 | `self.toolBar.addWidget(콤보 박스 등)`으로 Widget도 올릴 수 있다 |

## 6부 Dialog

### 6.1 표준 Dialog <sub>〔교재 23\~24장〕</sub>

```python
# 파일 고르기 : (경로, 선택한 필터) 를 돌려준다. 취소하면 경로가 빈 문자열
path, _ = QFileDialog.getOpenFileName(self, '파일 열기', '', '그림 파일(*.png *.jpg);;모든 파일(*)')
if path:
    self.lblImg.setPixmap(QPixmap(path))

path, _ = QFileDialog.getSaveFileName(self, '저장', '', '텍스트 파일(*.txt)')
folder = QFileDialog.getExistingDirectory(self, '폴더 선택')

# 알리기
QMessageBox.information(self, '알림', '저장했습니다.')
QMessageBox.warning(self, '경고', '제목을 입력해 주세요.')

# 물어보기 : 누른 버튼을 돌려준다. 버튼은 | 로 묶는다
r = QMessageBox.question(self, '확인', '삭제할까요?', QMessageBox.Yes | QMessageBox.No)
if r == QMessageBox.Yes:
    print('삭제')
```

| QMessageBox | 아이콘과 쓰임 |
|---|---|
| <b>information</b> | 정보 알림 |
| <b>question</b> | 질문. Yes / No 등을 고르게 한다 |
| <b>warning</b> | 경고 |
| <b>critical</b> | 심각한 오류 |

### 6.2 내가 만드는 Dialog <sub>〔교재 25장〕</sub>

```python
class dlgForm(QDialog, Ui_Dialog):
    def __init__(self, parent=None, flag=Qt.Dialog):
        super().__init__(parent, flag)
        self.setupUi(self)
```

| 여는 함수 | 모달 방식 | 다음 줄이 실행되는 때 | 리턴 값 |
|---|---|---|---|
| <b>exec()</b> | ApplicationModal<br>(다른 창을 모두 막는다) | Dialog가 <b>닫힌 뒤</b> | 1(Accepted) / 0(Rejected) / done()에 준 값 |
| <b>open()</b> | WindowModal<br>(부모 창만 막는다) | 뜨자마자 <b>바로</b> | 없음(None) |
| <b>show()</b> | NonModal<br>(아무것도 막지 않는다) | 뜨자마자 <b>바로</b> | 없음(None) |

| 닫는 방법 | result code | 발생하는 시그널 |
|---|---|---|
| <b>accept()</b> | QDialog.Accepted (1) | `accepted`, `finished(1)` |
| <b>reject(), × 버튼, Esc</b> | QDialog.Rejected (0) | `rejected`, `finished(0)` |
| <b>done(r)</b> | r | r이 1이면 accepted, 0이면 rejected, 그 밖에는 없음. `finished(r)`는 항상 |

`open()`이나 `show()`로 열 때는 Dialog 객체에 <b>부모를 주어야</b>(`dlgForm(self)`) 함수가 끝난 뒤에도 사라지지 않습니다.

### 6.3 Dialog와 데이터 주고받기 <sub>〔교재 26\~27장〕</sub>

<table>
<tr><th>방향</th><th>방법</th><th>코드</th></tr>
<tr><td><b>Main → Dialog</b></td><td>생성자의 인자</td><td><code>dlg = dlgForm(self, name=self.editName.text())</code></td></tr>
<tr><td rowspan="3"><b>Dialog → Main</b></td><td>① exec() 뒤에 get 메서드</td><td><code>if dlg.exec() == QDialog.Accepted: info = dlg.getInfo()</code></td></tr>
<tr><td>② accepted 시그널 + lambda</td><td><code>dlg.accepted.connect(lambda: self.print_info(dlg.getInfo()))</code><br><code>dlg.open()</code></td></tr>
<tr><td>③ 사용자 정의 시그널</td><td><code>dlg.user_signal.connect(self.print_info)</code> (3.6절)</td></tr>
</table>

①은 가장 간단하고, ②·③은 `open()`/`show()`처럼 기다리지 않는 방식에서 씁니다. ③은 Dialog를 닫지 않고도 여러 번 값을 보낼 수 있습니다('적용' 버튼).

> [!WARNING]
> <b>주의 — get 메서드는 지금 화면의 값을 읽어야 한다</b>
>
> 생성자에서 받은 값을 변수에 저장해 두고 `getNick()`에서 그 변수를 돌려주면, Dialog에서 고친 내용이 반영되지 않습니다. `return self.editNick.text()`처럼 <b>Widget에서 직접</b> 읽어 돌려줍니다.

## 7부 Event, Event Filter, Subclassing

### 7.1 Event가 흐르는 길 <sub>〔교재 28장〕</sub>

사용자 동작 → Event 객체 생성 → event queue → event loop(`app.exec_()`) → 대상 Widget의 `event()` → <b>event handler</b> → (handler 안에서) 시그널 방출 → 슬롯

- 시그널은 Widget이 Event를 처리한 <b>결과</b>로 내보내는 것이다. 시그널이 없는 동작(특정 키, 마우스 위치, 창 닫기)은 Event 단계에서 직접 처리한다.
- Widget이 처리하지 않은(ignore) Event는 <b>부모 Widget으로 전파</b>된다. Label 위를 클릭해도 Form의 `mousePressEvent`가 불리는 이유이다.
- 키보드 Event는 <b>포커스가 있는 Widget</b>이 먼저 받는다.

|   | Event | 시그널 / 슬롯 |
|---|---|---|
| <b>어디서 오는가</b> | 외부 요인(마우스, 키보드, 시스템) → event loop | 객체가 방출 |
| <b>받는 방법</b> | 정해진 이름의 handler를 재정의 (connect 없음) | `connect(슬롯)` |
| <b>주로 쓰는 때</b> | Widget을 만들거나 동작을 바꿀 때 | Widget을 사용할 때 |

### 7.2 Event Handler 재정의

```python
class Form(QMainWindow, Ui_MainWindow):
    def mousePressEvent(self, event):                # 이름과 인자를 그대로 지킨다
        if event.button() == Qt.LeftButton:
            print(event.x(), event.y())

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()

    def closeEvent(self, event):                     # 창을 닫으려 할 때
        r = QMessageBox.question(self, '종료', '끝낼까요?', QMessageBox.Yes | QMessageBox.No)
        if r == QMessageBox.Yes:
            event.accept()                           # 닫힌다
        else:
            event.ignore()                           # 닫히지 않는다
```

| handler | 불리는 때 | event에서 꺼내는 것 |
|---|---|---|
| <b>mousePressEvent / mouseReleaseEvent</b> | 마우스 버튼을 누를 때 / 뗄 때 | `button()`, `x()`, `y()`, `pos()` |
| <b>mouseDoubleClickEvent</b> | 더블 클릭 | 위와 같다 |
| <b>keyPressEvent / keyReleaseEvent</b> | 키를 누를 때 / 뗄 때 | `key()` → `Qt.Key_…`와 비교, `text()` |
| <b>closeEvent</b> | 창을 닫으려 할 때 | `accept()`, `ignore()` |
| <b>resizeEvent / paintEvent</b> | 크기가 바뀔 때 / 다시 그릴 때 | — |

### 7.3 Event Filter — 다른 Widget의 Event 가로채기 <sub>〔교재 29장〕</sub>

Designer로 올려놓은 Widget(예: `txtEditor`)의 handler는 Form에서 재정의할 수 없습니다. 이럴 때 event filter를 설치하면 그 Widget으로 가는 Event를 Form이 <b>먼저</b> 받습니다.

```python
from PyQt5.QtCore import Qt, QEvent

self.txtEditor.installEventFilter(self)      # ① 설치 (__init__ 에서)
self.pushButton.installEventFilter(self)

def eventFilter(self, obj, event):           # ② Form 의 메서드로 작성
    if obj == self.txtEditor:
        if event.type() == QEvent.KeyPress and event.key() == Qt.Key_Insert:
            mode = self.txtEditor.overwriteMode()
            self.txtEditor.setOverwriteMode(not mode)
    if obj == self.pushButton:
        if event.type() == QEvent.MouseButtonPress or \
                event.type() == QEvent.MouseButtonRelease:
            return True                      # ③ True : Event 를 여기서 없앤다
    return False                             # ④ False : 원래대로 전달 (반드시 있어야 한다)
```

| QEvent의 type | 뜻 | QEvent의 type | 뜻 |
|---|---|---|---|
| <b>QEvent.MouseButtonPress</b> | 마우스 누름 | QEvent.KeyPress | 키 누름 |
| <b>QEvent.MouseButtonRelease</b> | 마우스 뗌 | QEvent.KeyRelease | 키 뗌 |
| <b>QEvent.MouseButtonDblClick</b> | 더블 클릭 | QEvent.Close | 창 닫기 |

### 7.4 Subclassing과 Widget 승격 <sub>〔교재 30장〕</sub>

```python
# myButton.py
from PyQt5.QtWidgets import QPushButton

class myButton(QPushButton):                        # QPushButton 을 물려받는다
    def __init__(self, parent=None):
        super().__init__(parent)                    # parent 를 꼭 넘긴다
        self.clickCount = 0                         # 내가 추가한 데이터

    def mouseReleaseEvent(self, event):             # handler 오버라이딩
        self.clickCount = self.clickCount + 1
        QPushButton.mouseReleaseEvent(self, event)  # 기본 handler 호출

    def getCount(self):                             # 내가 추가한 메서드
        return self.clickCount
```

- handler를 오버라이딩하면 <b>원래 동작이 통째로 사라진다</b>. 버튼이 눌린 모양이 되지 않고 `clicked`도 나오지 않는다 → 기본 handler를 불러 준다(`super().mouseReleaseEvent(event)`로 써도 같다).
- <b>승격</b>: Designer에서 Push Button을 올리고 오른쪽 클릭 → "다음으로 승격…" → 승격된 클래스 이름 `myButton`, 헤더 파일 `myButton`(.py 없이 파일 이름) → 추가 → 승격.
- 승격하면 gui.py에 `from myButton import myButton`이 자동으로 들어간다. gui.py를 손으로 고치지 않는다.

| 하고 싶은 것 | 방법 |
|---|---|
| <b>내 창(Form)의 마우스·키·닫기 처리</b> | Form에서 handler 재정의 (7.2) |
| <b>화면에 올린 Widget 하나의 특정 Event 처리·차단</b> | event filter (7.3) |
| <b>같은 동작의 Widget을 여러 곳에서 재사용</b> | subclassing + 승격 (7.4) |

## 8부 QThread와 카메라

### 8.1 왜 스레드인가 <sub>〔교재 31장〕</sub>

슬롯이 실행되는 동안에는 event loop가 멈춥니다. 슬롯 안에서 `while` 반복이나 `time.sleep()`처럼 오래 걸리는 일을 하면 <b>창 전체가 멈춥니다</b>. 그런 일은 작업 스레드로 옮깁니다.

| 규칙 | 내용 |
|---|---|
| ① | 할 일은 `QThread`를 물려받은 class의 `run()`에 쓴다. `run()`이 끝나면 스레드도 끝난다 |
| ② | 시작은 `start()`. `run()`을 직접 부르면 메인 스레드에서 실행되어 화면이 멈춘다 |
| ③ | 작업 스레드에서 <b>Widget을 건드리지 않는다</b>. 시그널을 `emit()`하고, 화면은 Main의 슬롯이 바꾼다 |
| ④ | 스레드 객체는 `self.`에 보관한다. 창을 닫을 때 `stop()` + `wait()` |

#### mythread.py

```python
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
```

#### Main.py (Form 안)

```python
def __init__(self):
    super().__init__()
    self.setupUi(self)
    self.mythread = MyThread()
    self.mythread.send_command.connect(
        self.handle_command)
    self.btnStart.clicked.connect(
        self.start_click)
    self.btnStop.clicked.connect(
        self.mythread.stop)

def handle_command(self, cmd):
    pass    # 여기에서 화면을 바꾼다

def start_click(self):
    if self.mythread.is_running():
        return
    self.mythread.start()

def closeEvent(self, event):
    self.mythread.stop()
    self.mythread.wait()
    event.accept()
```

### 8.2 카메라 <sub>〔교재 32장〕</sub>

카메라는 프레임(사진 한 장)을 계속 읽어야 하므로 스레드에서 읽고, 한 장씩 시그널로 보냅니다. 준비: `pip install opencv-python`, 코드에서는 `import cv2`.

| 단계 | 코드 | 하는 일 |
|---|---|---|
| ① | `cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)` | 0번 카메라 열기 (CAP_DSHOW는 Windows 전용) |
| ② | `ret, cv_img = cap.read()` | 한 프레임 읽기 → (성공 여부, BGR 배열) |
| ③ | `rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)` | 색 순서를 Qt에 맞게 바꾸기 |
| ④ | `h, w, ch = rgb.shape`<br>`img = QImage(rgb.data, w, h, ch * w, QImage.Format_RGB888).copy()` | QImage로 변환. `.copy()`로 데이터를 따로 가진다 |
| ⑤ | `p = img.scaled(640, 480, Qt.KeepAspectRatio)` | 비율을 지키며 크기 맞추기 |
| ⑥ | `self.send_image.emit(p)` | 시그널로 Main에 전달 (`pyqtSignal(QImage)`) |
| ⑦ | `self.lblImg.setPixmap(QPixmap.fromImage(image))` | Main의 슬롯에서 화면에 표시 |
| ⑧ | `cap.release()` | 반복이 끝나면 카메라 해제 |

①\~⑥과 ⑧은 스레드(`run()`) 안에서, ⑦은 Main Window에서 합니다. 사용할 수 있는 카메라 목록은 `QCameraInfo.availableCameras()`(`PyQt5.QtMultimedia`)로 얻습니다.

## 9부 코드 패턴 모음 — "이럴 땐 이렇게"

모두 `Form` 클래스 안에서 쓰는 코드입니다. 이름(`self.…`)은 예시이므로 자기 화면의 objectName으로 바꿉니다.

### 9.1 입력과 표시

```python
# 입력 칸의 글자를 Label 에 표시
self.lblMsg.setText(self.linName.text())

# 입력 칸의 숫자로 계산 (잘못된 입력 대비)
try:
    total = int(self.linA.text()) + int(self.linB.text())
    self.lblResult.setText(str(total))
except ValueError:
    QMessageBox.warning(self, '입력 오류', '숫자를 입력해 주세요.')

# 빈칸 검사
title = self.linTitle.text().strip()          # 앞뒤 빈칸 제거
if title == '':
    return

# Enter 키로도 버튼과 같은 동작
self.linTitle.returnPressed.connect(self.add_item)

# 값이 바뀔 때마다 다른 Widget 에 반영 (슬롯 없이)
self.slider.valueChanged.connect(self.lcd.display)
self.spinBox.valueChanged.connect(self.progressBar.setValue)

# 문자열 만들기
self.lblInfo.setText('이름 : {} / 나이 : {}'.format(name, age))
self.lblInfo.setText(f'이름 : {name} / 나이 : {age}')
```

### 9.2 선택

```python
# 라디오 버튼 : 어느 것이 선택됐나
if self.rdoMale.isChecked():
    gender = '남자'
elif self.rdoFemale.isChecked():
    gender = '여자'
else:
    gender = '모름'

# 체크 박스 : 체크된 것들의 글자를 list 로
hobby = [c.text() for c in self.groupHobby.findChildren(QCheckBox) if c.isChecked()]
self.lblHobby.setText(','.join(hobby))        # list → '낚시,서핑'

# 콤보 박스
self.cmbOwner.addItems(['김민수', '이서연', '박지훈'])
owner = self.cmbOwner.currentText()

# 버튼 여러 개를 슬롯 하나로 (버튼 그룹)
self.buttonGroup.buttonClicked.connect(self.on_button)
def on_button(self, button):
    print(button.text())

# 버튼 켜고 끄기 / 페이지 바꾸기
self.btnSave.setEnabled(False)
self.stackedWidget.setCurrentIndex(1)
```

### 9.3 창과 Dialog

```python
# 확인하고 실행
r = QMessageBox.question(self, '삭제', '삭제할까요?', QMessageBox.Yes | QMessageBox.No)
if r == QMessageBox.Yes:
    self.delete_item()

# 파일을 골라 그림 표시
path, _ = QFileDialog.getOpenFileName(self, '열기', '', '그림 파일(*.png *.jpg)')
if path:
    self.lblImg.setPixmap(QPixmap(path))

# 내 Dialog 를 띄우고 결과 받기
dlg = dlgForm(self, name=self.editName.text())
if dlg.exec() == QDialog.Accepted:
    self.print_info(dlg.getInfo())

# 상태 바에 잠깐 알리기
self.statusbar.showMessage('저장했습니다', 3000)

# 메뉴의 '끝내기'
self.actionExit.triggered.connect(self.close)
```

### 9.4 값 저장과 화면 갱신

```python
# 데이터는 한 곳(list)에 두고, 화면은 그 데이터로 다시 그린다
self.tasks = []                               # __init__ 에서

def add_task(self):
    self.tasks.append({'title': self.linTitle.text(), 'done': False})
    self.refresh()

def refresh(self):
    self.listWidget.clear()
    for task in self.tasks:
        self.listWidget.addItem(task['title'])
    done = len([t for t in self.tasks if t['done']])
    self.progressBar.setRange(0, max(len(self.tasks), 1))
    self.progressBar.setValue(done)

# 파일로 저장 / 불러오기 (json)
import json, os
with open('tasks.json', 'w', encoding='utf-8') as f:
    json.dump(self.tasks, f, ensure_ascii=False, indent=2)
if os.path.exists('tasks.json'):
    with open('tasks.json', encoding='utf-8') as f:
        self.tasks = json.load(f)
```

9.4의 `listWidget`(QListWidget)과 `json`은 교재에서 자세히 다루지 않은 것으로, 작은 프로그램을 만들 때 자주 쓰여 넣었습니다.

## 10부 오류 해결표와 최종 점검

### 10.1 오류가 났을 때 확인할 것

오른쪽 끝의 숫자는 교재에서 그 내용을 설명한 절입니다.

| 증상 / 오류 메시지 | 원인과 해결 | 참고 |
|---|---|---|
| `No module named 'PyQt5'` | PyQt5 미설치, 또는 다른 Python에 설치됨 → `python -m pip install PyQt5` | 1.4 |
| `Must construct a QApplication before a QWidget` | QApplication을 Widget보다 먼저 만든다 | 2.3 |
| 창이 뜨지 않고 바로 끝난다 / 아무것도 안 보인다 | `w.show()` 또는 `sys.exit(app.exec_())`가 빠졌는지 확인 | 2.2 |
| `super-class __init__() … was never called` | `__init__`의 첫 줄에 `super().__init__()` | 2.5 |
| `No such file or directory: 'gui.ui'` | 실행 폴더가 다르다 → .py 파일 기준 경로 사용 | 3.6 |
| `No module named 'gui'`, 또는 Designer에서 고친 화면이 반영되지 않는다 | Main.py가 있는 폴더에서 실행했는지, Designer에서 저장했는지 확인 | 3.7 |
| `'Form' object has no attribute 'btnHello'` | objectName 철자·대소문자 확인, `setupUi` 뒤에서 사용 | 4.6 |
| `argument 1 has unexpected type 'NoneType'` | `connect()` 안의 슬롯에서 괄호를 뺀다 | 4.6 |
| 버튼을 한 번 눌렀는데 두 번 실행된다 | 같은 연결을 Designer와 코드 양쪽에서 했다 | 4.6 |
| styleSheet가 적용되지 않는다 | `속성: 값;` 형식(콜론, 세미콜론)과 철자 확인 | 5.7 |
| 그림이 나오지 않는다 | `pixmap.isNull()` 확인, 경로 확인, 리소스라면 `import res_rc` | 6.9 |
| LCD 숫자가 이상하다 | `setDigitCount()`로 자릿수를 늘린다 | 7.6 |
| 진행 바가 변하지 않는다 | 값이 범위를 벗어났다 → `setRange()` 확인 | 8.6 |
| 체크 박스가 하나만 체크된다 | 버튼 그룹의 exclusive → `setExclusive(False)` | 11.8 |
| 다른 질문의 라디오 버튼을 누르면 선택이 풀린다 | 부모가 같다 → 버튼 그룹이나 컨테이너로 나눈다 | 12.6 |
| 창을 키워도 안의 Widget이 그대로다 | 창(Central widget)에 Layout을 지정하지 않았다 | 14.7 |
| `… which already has a layout` | 한 Widget에 Layout을 두 번 지정했다 → `addLayout`으로 넣는다 | 14.7 |
| `invalid literal for int() …` | 입력 칸의 글자가 비었거나 숫자가 아니다 → Validator, `try ~ except` | 16.8 |
| SpinBox·Slider의 값이 99에서 멈춘다 | 기본 범위가 0\~99 → `setRange()`를 먼저 | 18.6 |
| `no attribute 'actionNew'` | action의 objectName이 다르다 → 동작 편집기에서 확인 | 20.7 |
| 상태 바의 메시지가 보이자마자 사라진다 | `showMessage()`의 시간 단위는 ms → 3초는 3000 | 21.6 |
| 파일 선택을 취소하면 오류가 난다 | 취소하면 경로가 빈 문자열 → `if path:`로 확인 | 23.8 |
| 메시지 박스에 버튼이 하나만 나온다 | 버튼은 쉼표가 아니라 `\|`로 묶는다 | 24.8 |
| Dialog가 뜨자마자 사라진다 | 부모 없이 만들어 `show()` → `dlgForm(self)`로 부모를 준다 | 25.7 |
| `'pyqtSignal' object has no attribute 'connect'` | 시그널을 `__init__` 안에서 만들었다 → 클래스 변수로 | 27.6 |
| event handler가 한 번도 불리지 않는다 | 이름의 철자·대소문자 확인(`mousePressEvent`). 키 Event는 포커스가 있는 Widget이 먼저 받는다 | 28.8 |
| `invalid result from Form.eventFilter()` | `eventFilter()`의 마지막에 `return False` | 29.6 |
| 직접 만든 버튼이 눌린 모양이 안 되고 clicked가 안 나온다 | 오버라이딩한 handler에서 기본 handler를 부른다 | 30.4 |
| `No module named 'mybutton'` | 승격할 때 헤더 파일 칸을 실제 파일 이름(`myButton`)으로 | 30.6 |
| 버튼을 누르면 창 전체가 멈춘다 | 슬롯에서 오래 걸리는 일을 했다, 또는 스레드를 `run()`으로 불렀다 → QThread + `start()` | 31.7 |
| `QThread: Destroyed while thread is still running` | 스레드를 `self.`으로 보관하고, `closeEvent`에서 `stop()` + `wait()` | 31.7 |
| `No module named 'cv2'` | `pip install opencv-python` | 32.7 |
| 카메라 영상의 색이 이상하다 (얼굴이 파랗다) | BGR → RGB 변환 `cv2.cvtColor(…, cv2.COLOR_BGR2RGB)` | 32.7 |
| 들여쓰기 오류 (`IndentationError`) | 클래스 안의 함수는 4칸, 함수 안의 코드는 8칸. 탭과 공백을 섞지 않는다 | — |

### 10.2 프로그램을 만드는 순서

1. <b>화면 설계</b> — 어떤 Widget을 어떤 objectName으로 놓을지 표로 적는다.
2. <b>시그널/슬롯 설계</b> — "누가(송신자) 무엇을 했을 때(시그널) 무엇을 하는가(슬롯)"를 표로 적는다.
3. <b>Designer</b> — 표대로 화면을 만들고 Layout을 지정해 저장한다.
4. <b>Main.py</b> — 틀(2.2절)을 붙이고, `__init__`에 처음 값과 `connect`를, 그 아래에 슬롯을 쓴다.
5. <b>한 기능씩 실행해 확인</b> — 슬롯에 `print()`를 넣어 불리는지 먼저 보고, 그다음 내용을 채운다.

> [!TIP]
> <b>더 알아보기 — 값은 한 곳에만 둔다</b>
>
> 같은 값을 변수, Label, 진행 바에 따로따로 저장하면 서로 어긋나기 쉽습니다. '진짜 값'은 한 곳(변수나 Widget 하나)에만 두고, 나머지는 시그널이나 `refresh()` 같은 함수 하나로 따라오게 합니다(교재 33장, 이 책 9.4절).

### 10.3 실행 전 점검표

| □ | 확인할 것 |
|---|---|
| □ | Main.py와 .ui 파일이 같은 폴더에 있고, 그 폴더에서 실행하는가 |
| □ | Designer에서 저장했는가. objectName의 철자와 대소문자가 코드와 같은가 |
| □ | `super().__init__()`과 `self.setupUi(self)`가 `__init__`의 맨 앞에 있는가 |
| □ | `connect()` 안의 슬롯 이름 뒤에 괄호가 없는가 (값을 넘길 때는 lambda) |
| □ | 슬롯이 시그널이 보내는 값을 받을 인자를 갖고 있는가 |
| □ | 창(centralwidget)에 Layout을 지정했는가 |
| □ | 숫자 입력 Widget의 범위(`setRange`)를 정했는가 |
| □ | 사용자 정의 시그널을 클래스 변수로 만들었는가 |
| □ | 스레드를 `self.`에 보관하고, `closeEvent`에서 멈추고 기다리는가 |
| □ | 들여쓰기가 맞는가 (클래스 안의 함수 4칸, 함수 안의 코드 8칸) |

### 10.4 확인 문제

1. PyQt 프로그램이 시작되어 창이 뜨기까지의 세 단계를 쓰세요.
2. `self.btnOk.clicked.connect(self.on_ok())`가 왜 오류인지 설명하고, 고쳐 쓰세요.
3. 슬롯 `show_msg(self, text)`에 '안녕'을 넘기도록 버튼의 `clicked`를 연결하는 한 줄을 쓰세요.
4. 학년과 성별 라디오 버튼이 하나만 선택됩니다. 해결책은 무엇인가요?
5. 창을 키워도 안의 Widget이 그대로입니다. 무엇을 빠뜨렸나요?
6. 입력 칸의 글자를 정수로 바꿀 때 대비해야 하는 것은 무엇인가요?
7. 메뉴와 툴 바에 같은 명령을 넣을 때 슬롯은 어디에 몇 번 연결하나요?
8. `exec()`와 `show()`로 Dialog를 열 때의 차이를 쓰세요.
9. Dialog with Buttons 템플릿으로 만든 Dialog는 코드에 connect가 없어도 OK로 닫힙니다. 왜인가요?
10. Designer로 올려놓은 Plain Text Edit의 Insert 키를 처리하려면 어떤 방법을 써야 하나요?
11. `eventFilter()`의 마지막 줄에 꼭 있어야 하는 것은 무엇인가요?
12. QPushButton을 물려받아 `mousePressEvent`를 바꿨더니 `clicked`가 안 나옵니다. 무엇을 추가하나요?
13. 슬롯 안에서 `time.sleep(5)`를 하면 어떻게 되나요? 해결책은?
14. 작업 스레드에서 Label의 글자를 바꾸려면 어떻게 해야 하나요?
15. OpenCV 영상을 그대로 QImage로 만들면 색이 이상합니다. 이유와 해결책은?

### 답

1. `QApplication` 생성 → 창을 만들고 `show()` → `app.exec_()`로 event loop 시작. (2.1)
2. 괄호 때문에 `on_ok`가 그 자리에서 실행되고 리턴 값(None)이 connect에 넘어간다. `self.btnOk.clicked.connect(self.on_ok)` (3.3)
3. `self.btn.clicked.connect(lambda: self.show_msg('안녕'))` (3.2)
4. 질문별로 Group Box 같은 컨테이너에 나눠 담거나 버튼 그룹으로 묶는다. (4.3)
5. 창(centralwidget)에 Layout을 지정하지 않았다. (4.5)
6. 빈칸이나 숫자가 아닌 글자 → `try ~ except ValueError` 또는 Validator. (4.6, 9.1)
7. QAction의 `triggered`에 한 번만. (5.1)
8. `exec()`는 닫힐 때까지 기다렸다가 결과를 돌려주고, `show()`는 바로 돌아와 다음 줄이 실행된다. (6.2)
9. Button Box의 accepted/rejected를 Dialog의 accept/reject에 잇는 연결이 .ui 파일 안에 들어 있다. (3.5)
10. event filter. `self.txtEditor.installEventFilter(self)`를 하고 Form에 `eventFilter()`를 쓴다. (7.3)
11. `return False`. 없으면 None이 리턴되어 TypeError가 난다. (7.3)
12. 오버라이딩한 handler 안에서 `QPushButton.mousePressEvent(self, event)`처럼 기본 handler를 부른다. (7.4)
13. 5초 동안 창 전체가 멈춘다. 그 일을 QThread의 `run()`으로 옮기고 `start()`로 시작한다. (8.1)
14. 스레드에서 시그널을 `emit()`하고, Main Window의 슬롯에서 `setText()`한다. (8.1)
15. OpenCV는 BGR, Qt는 RGB 순서이다. `cv2.cvtColor(img, cv2.COLOR_BGR2RGB)`로 바꾼다. (8.2)

## 부록 Widget · 클래스별 빠른 참조표

| Widget / 클래스 | import | 자주 쓰는 함수 | 자주 쓰는 시그널 |
|---|---|---|---|
| <b>QApplication</b> | QtWidgets | `QApplication(sys.argv)`, `exec_()` | — |
| <b>QWidget<br>(모든 Widget 공통)</b> | QtWidgets | `setGeometry`, `move`, `resize`, `show`, `setVisible`, `setEnabled`, `setMinimumSize`, `setMaximumSize`, `setStatusTip`, `setStyleSheet`, `setWindowTitle` | — |
| <b>QMainWindow</b> | QtWidgets | `setCentralWidget`, `menuBar`, `statusBar` | — |
| <b>QLabel</b> | QtWidgets | `setText`, `text`, `clear`, `setAlignment`, `setPixmap`, `setScaledContents`, `setWordWrap`, `setIndent`, `setTextFormat`, `setOpenExternalLinks`, `setFrameShape`, `setFrameShadow` | — |
| <b>QPixmap<br>(Widget 아님)</b> | QtGui | `QPixmap('경로')`, `scaled`, `scaledToWidth`, `scaledToHeight`, `size`, `isNull` | — |
| <b>QLCDNumber</b> | QtWidgets | `display`, `value`, `intValue`, `setDigitCount`, `setMode`, `setSegmentStyle`, `setSmallDecimalPoint` | — |
| <b>QProgressBar</b> | QtWidgets | `setRange`, `setValue`, `value`, `maximum`, `reset`, `setFormat`, `setOrientation`, `setInvertedAppearance`, `setTextVisible` | `valueChanged(int)` |
| <b>Line (QFrame)</b> | QtWidgets | `setFrameShape`, `setFrameShadow`, `setLineWidth` | — |
| <b>QPushButton</b> | QtWidgets | `setText`, `setShortcut`, `setCheckable`, `setChecked`, `isChecked`, `setAutoRepeat`, `setDefault`, `setFlat` | `clicked(bool)`, `pressed()`, `released()`, `toggled(bool)` |
| <b>QCheckBox</b> | QtWidgets | `isChecked`, `setChecked`, `checkState`, `setCheckState`, `setTristate`, `text` | `toggled(bool)`, `stateChanged(int)` |
| <b>QRadioButton</b> | QtWidgets | `isChecked`, `setChecked`, `text`, `setAutoExclusive` | `toggled(bool)`, `clicked(bool)` |
| <b>QButtonGroup<br>(Widget 아님)</b> | QtWidgets | `addButton`, `setExclusive`, `buttons`, `checkedButton` | `buttonClicked`, `buttonToggled` |
| <b>QGroupBox,<br>QFrame</b> | QtWidgets | `setTitle`, `setCheckable` / `setFrameShape`, `setFrameShadow` | `toggled(bool)` (checkable일 때) |
| <b>QToolBox,<br>QTabWidget,<br>QStackedWidget</b> | QtWidgets | `addItem` / `addTab` / `addWidget`, `setCurrentIndex`, `currentIndex`, `count` | `currentChanged(int)` |
| <b>QScrollArea</b> | QtWidgets | `setWidget`, `setWidgetResizable` | — |
| <b>Layout<br>(Widget 아님)</b> | QtWidgets | `QHBoxLayout`, `QVBoxLayout`, `QGridLayout`, `QFormLayout`: `addWidget`, `addLayout`, `addRow`, `addStretch` / Widget 쪽: `setLayout`, `setSizePolicy` | — |
| <b>QSplitter</b> | QtWidgets | `QSplitter(Qt.Horizontal)`, `addWidget` | — |
| <b>QLineEdit</b> | QtWidgets | `text`, `setText`, `clear`, `displayText`, `setEchoMode`, `setPlaceholderText`, `setMaxLength`, `setReadOnly`, `setInputMask`, `setValidator`, `hasAcceptableInput` | `textChanged(str)`, `textEdited(str)`, `returnPressed()`, `editingFinished()` |
| <b>Validator<br>(Widget 아님)</b> | QtGui | `QIntValidator`, `QDoubleValidator`, `QRegExpValidator` | — |
| <b>QComboBox</b> | QtWidgets | `addItem`, `addItems`, `count`, `currentIndex`, `currentText`, `setCurrentIndex`, `setEditable`, `clear` | `activated`, `currentIndexChanged`, `currentTextChanged`, `highlighted` |
| <b>QSpinBox,<br>QDoubleSpinBox</b> | QtWidgets | `setRange`, `setValue`, `value`, `setSingleStep`, `setPrefix`, `setSuffix`, `setWrapping`, `setDecimals` | `valueChanged` |
| <b>QSlider, QDial,<br>QScrollBar</b> | QtWidgets | `setRange`, `setValue`, `value`, `setSingleStep`, `setPageStep`, `setTracking` | `valueChanged(int)`, `actionTriggered(int)` |

| Widget / 클래스 | import | 자주 쓰는 함수 | 자주 쓰는 시그널 |
|---|---|---|---|
| <b>QAction</b> | QtWidgets | `setShortcut`, `setCheckable`, `isChecked`, `setEnabled`, `setIcon`, `trigger` | `triggered(bool)`, `toggled(bool)` |
| <b>QMenu</b> | QtWidgets | `setTitle`, `addAction`, `addSeparator` | `triggered(QAction)` |
| <b>QStatusBar</b> | QtWidgets | `showMessage`, `clearMessage`, `addWidget`, `addPermanentWidget` | `messageChanged(str)` |
| <b>QToolBar</b> | QtWidgets | `addAction`, `addWidget`, `addSeparator`, `setToolButtonStyle` | `actionTriggered(QAction)` |
| <b>QFileDialog</b> | QtWidgets | `getOpenFileName`, `getOpenFileNames`, `getSaveFileName`, `getExistingDirectory` | — |
| <b>QMessageBox</b> | QtWidgets | `information`, `question`, `warning`, `critical`, `setText`, `setIcon`, `setStandardButtons`, `addButton`, `clickedButton`, `exec_` | — |
| <b>QDialog</b> | QtWidgets | `exec`, `open`, `show`, `accept`, `reject`, `done`, `setWindowModality`, `result` | `accepted()`, `rejected()`, `finished(int)` |
| <b>pyqtSignal<br>(Widget 아님)</b> | QtCore | `pyqtSignal(type)`, `emit`, `connect` | — |
| <b>Event Handler<br>(QWidget의 메서드)</b> | QtWidgets | `mousePressEvent`, `mouseReleaseEvent`, `mouseDoubleClickEvent`, `keyPressEvent`, `closeEvent` / event 쪽: `button`, `x`, `y`, `key`, `text`, `type`, `accept`, `ignore` | — |
| <b>Event Filter<br>(QObject의 메서드)</b> | QtCore<br>(QEvent) | `installEventFilter`, `removeEventFilter`, `eventFilter(obj, event)` | — |
| <b>QPlainTextEdit</b> | QtWidgets | `toPlainText`, `setPlainText`, `overwriteMode`, `setOverwriteMode` | `textChanged()` |
| <b>QThread<br>(Widget 아님)</b> | QtCore | `start`, `run`(재구현), `msleep`, `isRunning`, `isFinished`, `wait` | `started()`, `finished()` |
| <b>QImage<br>(Widget 아님)</b> | QtGui | `QImage(data, w, h, 줄 바이트, 형식)`, `copy`, `scaled` / `QPixmap.fromImage` | — |
| <b>OpenCV<br>(PyQt 아님)</b> | cv2 | `VideoCapture`, `isOpened`, `read`, `release`, `cvtColor` | — |

`Qt.AlignCenter`, `Qt.Vertical`, `Qt.RichText` 같은 값은 `from PyQt5.QtCore import Qt`가 필요합니다.
