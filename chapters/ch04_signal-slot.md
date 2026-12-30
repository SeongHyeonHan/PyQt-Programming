[📚 목차](../README.md) &nbsp;|&nbsp; [← 3장](ch03_qt-designer.md) &nbsp;|&nbsp; [5장 →](ch05_qwidget-stylesheet.md)

# 4장 시그널과 슬롯

> <b>🎯 이 장에서 배우는 것</b>
>
> - Event driven 방식과 시그널·슬롯의 뜻
> - `송신자.시그널.connect(수신자.슬롯)` 한 줄의 의미
> - Qt가 미리 만들어 둔 슬롯(`clear`)을 연결하는 방법
> - 내가 만든 함수를 슬롯으로 연결하는 방법

## 4.1 Event driven 방식

지금까지 배운 Python 프로그램은 위에서 아래로 한 줄씩 차례로 실행되고 끝났습니다. GUI 프로그램은 다릅니다.

- <b>Event</b>: 마우스 클릭, 버튼 클릭과 같이 함수나 메서드를 실행시키는 사용자의 동작
- GUI 프로그램은 순차적으로 실행되지 않고 event에 대응되는 함수나 메서드를 실행한다.
- GUI를 구성하기 위해 사용되는 widget들은 event를 만들어 내는 역할을 한다.

이렇게 "사건이 일어나면 그에 맞는 코드가 실행되는" 방식을 <b>Event driven(이벤트 구동) 방식</b>이라고 합니다. 프로그램은 2장에서 배운 이벤트 루프(`app.exec_()`) 안에서 기다리고 있다가, 사용자가 무언가를 하면 그때 움직입니다.

## 4.2 시그널과 슬롯

| 용어 | 정의 | 비유 |
|---|---|---|
| <b>시그널(Signal)</b> | PyQt widget은 하나 또는 그 이상의 이벤트의 응답으로 지정된 시그널을 발생시킨다. 시그널 자체는 아무런 일도 수행하지 않고, 슬롯에 연결하면 슬롯을 호출한다. | 초인종 소리. "버튼이 눌렸어요!" 하고 알리기만 한다. |
| <b>슬롯(Slot)</b> | 특정 시그널과 연결되어 호출되는 메서드나 Python의 함수 | 초인종 소리를 듣고 문을 여는 행동 |

<p align="center">
<img src="../images/fig04.png" width="702" alt="그림">
</p>

하나의 시그널이 여러 슬롯에 연결되거나, 여러 시그널이 하나의 슬롯에 연결되는 것도 가능합니다.

### 연결하는 문법

<b>`송신자object.시그널.connect(수신자object.slot함수명)`</b>

```python
self.btnClear.clicked.connect(self.lblHello.clear)
```

| 부분 | 뜻 |
|---|---|
| <b>`self.btnClear`</b> | 송신자. 시그널을 내보내는 widget (버튼) |
| <b>`.clicked`</b> | 시그널. "클릭되었다"는 신호 |
| <b>`.connect( … )`</b> | "이 시그널이 발생하면 괄호 안의 것을 실행하라"고 연결하는 함수 |
| <b>`self.lblHello.clear`</b> | 슬롯. 수신자(Label)가 가진 `clear` 메서드 — Label의 글자를 지운다 |

> [!WARNING]
> <b>주의 — 슬롯 이름 뒤에 괄호를 붙이지 않습니다</b>
>
> `connect(self.lblHello.clear)`가 맞고 `connect(self.lblHello.clear())`는 틀립니다. 괄호를 붙이면 "지금 당장 실행하라"는 뜻이 되고, 괄호가 없어야 "나중에 실행할 함수는 이것"이라고 <i>이름만</i> 알려 주는 것이 됩니다. (4.6절 참고)

## 4.3 예제 1 — 버튼을 클릭하면 Hello World 지우기

"[예제1] 버튼을 클릭하면 Hello World를 지워 보자." 버튼의 `clicked` 시그널을 Label이 원래 가지고 있는 `clear()` 슬롯에 연결합니다. 슬롯이 이미 만들어져 있으므로 함수를 새로 작성할 필요가 없습니다.

### 1. GUI 구성 [1-1]

1. 새 폼(Main Window)에 Push Button과 Label을 하나씩 추가한다.
2. 속성 편집기에서 objectName을 적절하게 변경한다. 버튼은 <b>`btnClear`</b>, Label은 <b>`lblHello`</b>.
3. Label과 Push Button의 캡션을 변경한다. → 변경할 속성은 <b>`text` 속성</b>이다. Label은 `Hello World`, 버튼은 `clear`.
4. Widget을 더블 클릭해서 캡션을 바꿀 수도 있다.

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>캡션(caption)</b> — Widget 위에 쓰여 있는 글자.
> - <b>이름 붙이는 습관</b> — 이 교재의 예제는 버튼에 `btn`, Label에 `lbl`을 앞에 붙였습니다. 이름만 보고도 어떤 종류의 widget인지 알 수 있어 좋은 습관입니다.

### 2. 시그널과 슬롯의 연결 [1-2]

Qt Designer는 시그널/슬롯 편집을 위한 모드를 지원합니다. 시그널/슬롯 편집 모드에서는 화면(widget 배치) 변경이 불가능합니다.

1. 도구 모음에서 <b>시그널/슬롯 편집</b> 아이콘을 누른다. 단축키는 <kbd>F4</kbd>.
2. 버튼(`btnClear`) 위에서 마우스를 누른 채 Label(`lblHello`)까지 끌어다 놓는다. 빨간 화살표가 이어진다.
3. '연결 설정' 창이 뜬다. 왼쪽(btnClear) 목록에서 <b>생성할 signal</b>로 `clicked()`를 선택한다.
4. 오른쪽(lblHello) 목록에서 <b>slot 메서드</b>로 `clear()`를 선택하고 확인을 누른다.

### 3. 미리 보기로 확인 [1-3]

- 위젯 편집 모드로 돌아와( 단축키 <kbd>F3</kbd>) 미리 보기(<kbd>Ctrl</kbd>+<kbd>R</kbd>)에서 버튼을 클릭해 본다. 코드를 한 줄도 쓰지 않았는데 글자가 지워진다.
- 오른쪽 아래의 시그널/슬롯 편집기에 설정한 내용이 '송신자 btnClear / 시그널 clicked() / 수신자 lblHello / 슬롯 clear()'로 표시된다. 이 편집기에서 직접 시그널/슬롯을 지정할 수도 있다.
- 이 .ui 파일을 Python으로 변환하면 다음 한 줄이 들어 있다.

```python
self.btnClear.clicked.connect(self.lblHello.clear)
```

즉 Designer에서 화살표를 그은 것이 4.2절의 `connect` 한 줄로 바뀝니다. 이 문장을 직접 코딩하는 것도 가능합니다. 폼은 `gui_clear.ui`라는 이름으로 실습 폴더에 저장합니다.

### 4. 작성된 UI를 Python에서 실행 [1-4]

3장의 방법 2(`loadUiType`)로 실행합니다. 연결은 .ui 파일 안에 들어 있으므로 Python 쪽에는 연결 코드가 없습니다.

📄 <b>[ex06_clear_ui.py](../examples/ex06_clear_ui.py)</b>

```python
import os
import sys
from PyQt5.QtWidgets import *
from PyQt5 import uic

# 이 .py 파일과 같은 폴더에 있는 gui_clear.ui 를 찾는다
UI_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gui_clear.ui')
form_class, base_class = uic.loadUiType(UI_PATH)


class Form(base_class, form_class):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        # 시그널/슬롯 연결은 Designer에서 이미 해 두었으므로
        # 여기에는 아무 코드도 필요 없다.


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

7번째 줄은 3.6절에서 소개한, .py 파일이 있는 폴더에서 .ui 파일을 찾도록 하는 코드입니다.

### 같은 프로그램을 코드만으로

Designer 없이도 실행해 볼 수 있도록 같은 화면과 연결을 코드로 옮겼습니다. Designer가 대신 써 주던 일을 직접 쓰는 것뿐이고, 핵심은 23번째 줄 하나입니다.

📄 <b>[ex06_clear_code.py](../examples/ex06_clear_code.py)</b>

```python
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
```

| 줄 | 설명 |
|---|---|
| 2 | `Qt.AlignCenter`(가운데 정렬)를 쓰기 위해 QtCore 모듈에서 `Qt`를 가져온다. |
| 12\~13 | Central widget을 만든다(2.5절). |
| 15\~17 | Label을 만든다. `self.lblHello`처럼 앞에 `self.`을 붙여 저장해야 클래스 안의 다른 곳에서도 이 Label을 쓸 수 있다. Designer의 objectName과 같은 이름을 썼다. |
| 19\~20 | 버튼을 만든다. `QPushButton('글자', 부모)`. |
| 23 | <b>시그널/슬롯 연결.</b> btnClear가 클릭되면 lblHello의 clear가 실행된다. |

#### 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex06_clear_code.png" width="200" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex06_clear_code_b.png" width="200" alt="clear 버튼을 클릭한 뒤"><br><sub>clear 버튼을 클릭한 뒤</sub></td>
</tr>
</table>

<p align="center"><sub>버튼을 누르면 Label의 글자가 지워진다. (Label이 사라진 것이 아니라 글자만 빈 글자가 된 것이다.)</sub></p>

## 4.4 예제 2 — 사용자 슬롯 만들기

"[예제2] 버튼을 누르면 글자가 변경되게 해 보자." `btnHello`를 클릭하면 `lblMsg`에 Hello를, `btnWorld`를 클릭하면 World를 표시합니다. 이번에는 Label에 "Hello라고 써라"라는 슬롯이 미리 만들어져 있지 않으므로 <b>실행할 함수를 직접 작성</b>해야 합니다.

### 1. GUI 구성 [2-1]

| Widget | objectName | text |
|---|---|---|
| Label | `lblMsg` | message |
| Push Button | `btnHello` | Hello |
| Push Button | `btnWorld` | World |

시그널/슬롯은 어떻게 설정해야 하는가?

- 시그널: `btnHello.clicked`, `btnWorld.clicked`
- 슬롯은? → 사용자가 실행할 함수를 작성해야 한다.

```python
self.btnHello.clicked.connect(self.print_hello)
self.btnWorld.clicked.connect(self.print_world)
```

### 2. 연결하는 두 가지 길 [2-2]

#### (가) Designer의 시그널/슬롯 편집 모드에서

1. 시그널/슬롯 편집 모드에서 버튼을 끌어 <b>폼의 빈 곳(window)</b>에 놓는다. — 연결 지점을 window로 지정
2. 연결 설정 창 오른쪽(MainWindow) 아래의 <b>편집</b>을 클릭한다.
3. 'MainWindow의 시그널/슬롯' 창의 슬롯 목록 아래 <b>+</b> 버튼으로 추가하고자 하는 slot 이름 `print_hello()`, `print_world()`를 추가한다.
4. 왼쪽에서 `clicked()`, 오른쪽에서 방금 추가한 슬롯을 골라 확인한다.

#### (나) Python 코드에서 직접

Designer에서는 화면만 만들고, 위의 `connect` 두 줄을 `setupUi` 다음에 직접 쓴다.

> [!NOTE]
> <b>도움말</b>
>
> 시그널/슬롯 편집기를 사용하면 편리하기는 하나 코드상에서 시그널/슬롯 관계 파악이 어렵다. 추후 시그널/슬롯 관련 고급 기능을 사용하려면 직접 코딩하는 방법이 유리하다.

이 교재의 예제는 <b>(나) 방법</b>을 씁니다.

### 3. 지정된 슬롯 작성 [2-3]

Designer에서 위 표대로 화면을 만들어 `gui_msg.ui`로 저장한 다음, 아래 코드를 작성합니다.

📄 <b>[ex07_user_slot_ui.py](../examples/ex07_user_slot_ui.py)</b>

```python
import os
import sys
from PyQt5.QtWidgets import *
from PyQt5 import uic

UI_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gui_msg.ui')
form_class, base_class = uic.loadUiType(UI_PATH)


class Form(base_class, form_class):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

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
```

| 줄 | 설명 |
|---|---|
| 6\~7 | `gui_msg.ui`를 읽어 form_class와 base_class를 얻는다. |
| 13 | UI를 구성한다. 이 줄 <b>다음부터</b> `self.btnHello` 등을 쓸 수 있다. |
| 16\~17 | <b>시그널/슬롯 연결.</b> (가) 방법으로 Designer에서 연결했다면 .ui 파일에 이미 포함되어 있기 때문이다. Designer에서 연결하지 않았다면(이 교재의 방식) 주석을 풀어서 써야 한다. |
| 19\~20 | 슬롯 `print_hello`. 클래스 안의 함수는 첫 번째 인자로 항상 `self`를 받는다. `self.lblMsg.setText("Hello")`로 Label의 글자를 바꾼다. |
| 22\~23 | 슬롯 `print_world`. 같은 방식으로 World를 표시한다. |

- Designer의 미리 보기 모드에서는 버튼을 클릭해도 동작하지 않는다 → slot이 없기 때문이다. (슬롯은 Python 코드 안에 있는데 Designer는 Python 코드를 모른다.)
- Python 코드를 실행하여 동작 여부를 살펴본다.

### 같은 프로그램을 코드만으로

📄 <b>[ex07_user_slot_code.py](../examples/ex07_user_slot_code.py)</b>

```python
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
```

#### 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex07_user_slot_code.png" width="256" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex07_user_slot_code_b.png" width="256" alt="Hello 버튼 클릭"><br><sub>Hello 버튼 클릭</sub></td>
<td align="center" valign="bottom"><img src="../images/ex07_user_slot_code_c.png" width="256" alt="World 버튼 클릭"><br><sub>World 버튼 클릭</sub></td>
</tr>
</table>

<p align="center"><sub>버튼을 누를 때마다 위쪽 Label의 글자가 바뀐다.</sub></p>

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - 버튼을 하나 더 만들어(`btnClear`) 누르면 Label이 지워지게 해 보세요. 4.3절의 `clear` 슬롯을 그대로 쓰면 됩니다.
> - `print_hello` 안에 `print("Hello 버튼 눌림")`을 한 줄 추가하고, 버튼을 누를 때 터미널에 무엇이 나오는지 확인해 보세요.

## 4.5 연결에 쓰인 것들의 정체 살펴보기

`connect` 줄에 나오는 각 부분이 무엇인지 `type()`으로 출력해 봅니다. 예제 2의 `__init__` 끝에 `print` 다섯 줄을 추가합니다. 이 예제부터는 3.7절에서 본 <b>Main.py + gui.ui 형식</b>으로 싣습니다. 화면은 예제 2와 같습니다.

🖼️ <b>화면 구성 — ex08_types / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 260 × 130 · windowTitle: <b>MainWindow</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| lblMsg | QLabel | text: <b>message</b> · geometry: (80, 20, 100, 20) |
| btnHello | QPushButton | text: <b>Hello</b> · geometry: (30, 60, 90, 35) |
| btnWorld | QPushButton | text: <b>World</b> · geometry: (140, 60, 90, 35) |

📄 <b>[ex08_types / Main.py](../examples/ex08_types/Main.py)</b>

```python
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


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # 시그널/슬롯 연결
        self.btnHello.clicked.connect(self.print_hello)
        self.btnWorld.clicked.connect(self.print_world)

        print(type(self))
        print(type(self.btnHello))
        print(type(self.btnHello.clicked))
        print(type(self.btnHello.clicked.connect))
        print(type(self.print_hello))

    def print_hello(self):
        self.lblMsg.setText("Hello")

    def print_world(self):
        self.lblMsg.setText("World")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

19\~21번째 줄이 연결, 23\~27번째 줄이 추가한 다섯 줄입니다.

<b>실행 결과 (터미널 출력)</b>

```text
<class '__main__.Form'>
<class 'PyQt5.QtWidgets.QPushButton'>
<class 'PyQt5.QtCore.pyqtBoundSignal'>
<class 'builtin_function_or_method'>
<class 'method'>
```

| 출력한 것 | 결과의 뜻 |
|---|---|
| `self` | 우리가 만든 `Form` 클래스의 객체 |
| `self.btnHello` | QtWidgets 모듈의 `QPushButton` 객체 |
| `self.btnHello.clicked` | `pyqtBoundSignal` — 버튼에 묶여 있는 '시그널' 객체. 시그널은 함수가 아니라 `connect`라는 기능을 가진 물건이다. |
| `self.btnHello.clicked.connect` | 시그널이 가진 내장 메서드(함수) |
| `self.print_hello` | `method` — 우리가 만든 메서드. 괄호 없이 쓰면 '실행 결과'가 아니라 '함수 그 자체'라는 것을 보여 준다. |

> [!TIP]
> <b>더 알아보기 — 여러 개 연결하기</b>
>
> 4.2절의 "하나의 시그널이 여러 슬롯에, 여러 시그널이 하나의 슬롯에 연결 가능하다"는 말을 코드로 쓰면 다음과 같습니다.
>
> ```python
> # 시그널 하나 -> 슬롯 둘 : Hello 버튼을 누르면 글자도 바꾸고 터미널에도 알린다
> self.btnHello.clicked.connect(self.print_hello)
> self.btnHello.clicked.connect(self.say_clicked)
>
> # 시그널 둘 -> 슬롯 하나 : 어느 버튼을 눌러도 Label을 지운다
> self.btnHello.clicked.connect(self.lblMsg.clear)
> self.btnWorld.clicked.connect(self.lblMsg.clear)
> ```

## 4.6 자주 하는 실수

#### ❌ ① connect 안의 슬롯 이름에 괄호를 붙였다

```python
self.btnHello.clicked.connect(self.print_hello())    # 틀림
self.btnHello.clicked.connect(self.print_hello)      # 맞음
```

<b>터미널 출력</b>

```text
TypeError: argument 1 has unexpected type 'NoneType'
```

괄호를 붙이면 연결하는 순간 함수가 한 번 실행되어 버리고, 그 결과값(None)을 연결하려다 오류가 납니다.

#### ❌ ② objectName과 코드의 이름이 다르다

<b>터미널 출력</b>

```text
AttributeError: 'Form' object has no attribute 'btnHello'
```

Designer의 objectName이 `pushButton` 그대로이거나 `btnhello`처럼 대소문자가 다른 경우입니다. 객체 탐색기에서 이름을 다시 확인합니다. `self.setupUi(self)`보다 <b>위에서</b> widget을 쓰려고 해도 같은 오류가 납니다.

#### ❌ ③ 같은 연결을 두 번 했다

Designer의 시그널/슬롯 편집기에서도 연결하고 코드에서도 `connect`를 쓰면 연결이 두 개가 되어, 버튼을 한 번 눌렀을 때 슬롯이 <b>두 번</b> 실행됩니다(실행해서 확인). 연결은 한 곳에서만 합니다.

#### ❌ ④ 슬롯 함수를 클래스 밖에 쓰거나 self를 빠뜨렸다

`def print_hello(self):`는 `class Form` 안에, `def __init__`과 같은 깊이로 들여 써야 합니다. 괄호 안의 `self`를 빠뜨리면 함수 안에서 `self.lblMsg`를 쓸 수 없습니다.

> <b>📌 4장 핵심 정리</b>
>
> - GUI 프로그램은 이벤트가 일어날 때 그에 대응하는 함수를 실행한다(Event driven).
> - 시그널은 "일이 일어났다"는 알림, 슬롯은 그때 실행되는 함수이다.
> - 연결 문법: `송신자.시그널.connect(수신자.슬롯)` — 슬롯에는 괄호를 붙이지 않는다.
> - 슬롯은 Qt가 만들어 둔 것(`clear`)일 수도 있고, 내가 만든 메서드(`print_hello`)일 수도 있다.
> - 연결은 Designer에서 해도 되고 코드에서 해도 되지만, 한 곳에서만 한다.

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 3장](ch03_qt-designer.md) &nbsp;|&nbsp; [5장 →](ch05_qwidget-stylesheet.md)
