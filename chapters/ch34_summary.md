[📚 목차](../README.md) &nbsp;|&nbsp; [← 33장](ch33_counter-project.md) &nbsp;|&nbsp; [부록 →](appendix.md)

# 34장 핵심 정리

## 34.1 한눈에 보는 PyQt 프로그램의 뼈대

#### 코드만으로 만들 때

```python
import sys
from PyQt5.QtWidgets import (QApplication,
        QMainWindow, QWidget, QLabel)

class Form(QMainWindow):
    def __init__(self):
        super().__init__()
        central = QWidget()
        self.setCentralWidget(central)
        self.lbl = QLabel('글자', central)
        # 시그널.connect(슬롯)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

#### Designer의 gui.ui + Main.py (이 교재의 기본 틀)

```python
import sys, subprocess
from PyQt5.QtWidgets import *

GUI_FILE_NAME = 'gui'
subprocess.run([sys.executable,
    '-m', 'PyQt5.uic.pyuic',
    '-x', f'{GUI_FILE_NAME}.ui',
    '-o', f'{GUI_FILE_NAME}.py'])
from gui import Ui_MainWindow

class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        # 속성 설정, 시그널.connect(슬롯)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 34.2 장별 핵심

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

## 34.3 Widget별 빠른 참조표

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

## 34.4 오류가 났을 때 확인할 것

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

## 34.5 PyQt5와 PyQt6의 차이

이 교재의 범위 안에서 달라지는 점만 모았습니다. PyQt 6에서 직접 확인한 내용입니다.

| 항목 | PyQt5 (이 교재) | PyQt6 |
|---|---|---|
| <b>설치</b> | `pip install PyQt5` | `pip install PyQt6` |
| <b>import</b> | `from PyQt5.QtWidgets import …` | `from PyQt6.QtWidgets import …` |
| <b>이벤트 루프</b> | `app.exec_()` | `app.exec()` (`exec_`는 없음) |
| <b>상수(enum) 이름</b> | `Qt.AlignCenter`<br>`Qt.Vertical`<br>`QFrame.Box`<br>`QLCDNumber.Hex` | 종류 이름을 중간에 넣어야 한다<br>`Qt.AlignmentFlag.AlignCenter`<br>`Qt.Orientation.Vertical`<br>`QFrame.Shape.Box`<br>`QLCDNumber.Mode.Hex` |
| <b>.ui 변환</b> | `pyuic5`, `python -m PyQt5.uic.pyuic` | `pyuic6` |
| <b>리소스 변환</b> | `pyrcc5` | 제공되지 않음 → 그림은 파일 경로로 직접 불러온다 |

## 34.6 확인 문제

책을 덮고 답해 보세요. 답은 부록 C에 있습니다.

1. PyQt 프로그램에서 QApplication 객체는 몇 개 있어야 하고, 언제 만들어야 하나요?
2. `label = QLabel(w)`에서 `w`는 무엇을 뜻하나요? `w`를 빼면 어떻게 되나요?
3. `w.setGeometry(100, 200, 300, 400)`에서 네 숫자는 각각 무엇인가요?
4. Designer에서 Label의 objectName을 `lblName`으로 정했습니다. 코드에서 이 Label의 글자를 '홍길동'으로 바꾸는 한 줄을 쓰세요.
5. .ui 파일을 쓰는 세 가지 방법 중 Auto Complete를 쓸 수 없는 방법은 무엇인가요?
6. `self.btnOk.clicked.connect(self.on_ok())`는 무엇이 잘못되었나요?
7. Label에 그림과 글자를 동시에 보여 주려면 어떻게 해야 하나요?
8. 리소스 파일의 접두사가 `icon`이고 파일이 `images/a.png`일 때, QPixmap에 넘길 경로는 무엇인가요?
9. QLCDNumber에 123456을 표시하려는데 제대로 나오지 않습니다. 무엇을 바꿔야 하나요?
10. QProgressBar를 busy 표시로 만들려면 어떻게 하나요?
11. 보통 버튼을 한 번 클릭했을 때 발생하는 시그널을 순서대로 쓰세요.
12. toggle 버튼의 현재 눌림 상태를 슬롯에서 알아내는 방법 두 가지를 쓰세요.
13. 3상태 체크 박스가 부분 체크(1)에서 체크(2)로 바뀔 때 `toggled` 시그널이 발생하지 않는 이유는 무엇인가요?
14. 체크 박스 네 개를 QButtonGroup에 넣었더니 하나만 체크됩니다. 무엇을 바꿔야 하나요?
15. 학년과 성별 라디오 버튼을 한 창에 놓았더니 둘 중 하나만 선택됩니다. 해결책 두 가지를 쓰세요.
16. Stacked Widget과 Tab Widget의 가장 큰 차이는 무엇인가요?
17. 절대 좌표로 Widget을 배치할 때의 문제점을 두 가지 쓰세요.
18. Layout 안의 버튼이 세로로 늘어나지 않습니다. 이유와 해결 방법은 무엇인가요?
19. '저장' 버튼을 항상 창의 오른쪽 끝에 두려면 Spacer를 어디에 넣어야 하나요?
20. QLineEdit의 `textChanged`와 `textEdited`의 차이는 무엇인가요?
21. 비밀번호 입력 칸에서 입력한 실제 글자를 읽으려면 `text()`와 `displayText()` 중 무엇을 써야 하나요?
22. "0\~100 사이의 정수만" 입력받으려면 InputMask와 Validator 중 무엇을 써야 하나요? 그 이유는?
23. 콤보 박스에서 이미 선택된 항목을 다시 골랐을 때 발생하는 시그널은 `activated`와 `currentIndexChanged` 중 무엇인가요?
24. 슬라이더의 값이 바뀔 때마다 LCD에 표시하려고 합니다. 슬롯 함수를 만들지 않고 연결하는 한 줄을 쓰세요. (객체 이름: `slider`, `lcd`)
25. 메뉴와 툴 바에 같은 '저장' 명령을 넣으려고 합니다. 슬롯은 어디에 몇 번 연결해야 하나요?
26. 상태 바에 "저장했습니다"를 2초 동안만 표시하는 한 줄을 쓰세요.
27. `QFileDialog.getOpenFileName()`이 돌려주는 값은 어떤 모양인가요? 사용자가 취소했는지는 어떻게 알 수 있나요?
28. "삭제할까요?"라고 묻고 Yes를 눌렀을 때만 `print('삭제')`를 실행하는 코드를 쓰세요.
29. Dialog를 여는 `exec()`와 `show()`의 차이를 '다음 줄이 언제 실행되는가'로 설명하세요.
30. 사용자 정의 시그널을 `__init__` 안에서 `self.sig = pyqtSignal(str)`로 만들면 안 되는 이유는 무엇인가요?
31. Event와 시그널의 차이를 '어디에서 오는가'와 '어떻게 받는가'로 설명하세요.
32. Label 위를 클릭했는데 Form의 `mousePressEvent`가 불렸습니다. 이유는 무엇인가요?
33. `eventFilter()`에서 True를 리턴하는 것과 False를 리턴하는 것의 차이는 무엇인가요?
34. QPushButton을 물려받아 `mousePressEvent`를 오버라이딩했더니 `clicked`가 나오지 않습니다. 무엇을 추가해야 하나요?
35. 스레드의 `run()`을 직접 부르면 안 되고 `start()`를 불러야 하는 이유는 무엇인가요?
36. 작업 스레드에서 Label의 글자를 바꾸고 싶습니다. 어떻게 해야 하나요?
37. OpenCV로 읽은 영상을 QLabel에 표시하기까지의 변환 순서를 쓰세요.

## 34.7 다음에 공부하면 좋은 것

이 교재는 PyQt의 기초(Hello World부터 Dialog, Event, 스레드, 카메라까지)를 다루었습니다. 여기까지 익혔다면 다음 주제로 넘어가 보세요.

- <b>나머지 표준 Dialog</b> — 23장에서 이름만 본 QColorDialog, QFontDialog, QInputDialog. 쓰는 방법은 QFileDialog와 비슷합니다.
- <b>파일 읽고 쓰기</b> — QFileDialog로 고른 경로의 파일을 Python의 `open()`으로 읽고 저장하면 20장의 Note Pad를 완성할 수 있습니다.
- <b>여러 줄 입력과 목록</b> — 14.6절에서 자리만 차지했던 Text Edit, 13.8절에서 잠깐 쓴 목록(List Widget) 등
- <b>QTimer</b> — 31장의 LED처럼 "일정 시간마다 한 번" 하는 단순한 일은 스레드 없이 QTimer의 `timeout` 시그널로도 만들 수 있습니다.
- <b>영상 처리</b> — 32장에서 읽어 온 프레임에 OpenCV 함수를 적용하면 흑백 변환, 윤곽선 찾기, 얼굴 찾기 같은 기능을 더할 수 있습니다.
- <b>buddy</b> — 6장에서 미뤄 둔 기능. 이제 입력 Widget을 배웠으므로 Label의 buddy로 입력 칸을 지정해 볼 수 있습니다.

#### 참고 문서

- 참고 문서: https://doc.bccnsoft.com/docs/PyQt5/index.html , https://doc.qt.io/qt-5/stylesheet-reference.html
- Qt 5 공식 문서(클래스별 속성·함수·시그널 설명): https://doc.qt.io/qt-5/
- PyQt5 공식 문서: https://www.riverbankcomputing.com/static/Docs/PyQt5/

===================================================== APPENDIX

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 33장](ch33_counter-project.md) &nbsp;|&nbsp; [부록 →](appendix.md)
