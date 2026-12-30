[📚 목차](../README.md) &nbsp;|&nbsp; [← 9장](ch09_line.md) &nbsp;|&nbsp; [11장 →](ch11_qcheckbox.md)

# 10장 QPushButton — 명령을 내리는 버튼

> <b>🎯 이 장에서 배우는 것</b>
>
> - QPushButton의 속성 7가지 — 단축키, toggle 버튼, 자동 반복 등
> - 버튼이 내보내는 시그널 4가지와 발생 순서
> - `clicked(bool)`이 전달하는 값을 슬롯에서 받는 방법

## 10.1 ① 역할과 사용 목적

QPushButton은 <b>가장 일반적으로 명령 수행을 위해 사용되는 widget</b>입니다.

- Command button이라고도 부른다.
- 동작 수행 명령 또는 물음에 답하는 용도로 사용한다 (OK, Cancel, Close, Yes …).

4장에서 이미 버튼의 `clicked` 시그널을 슬롯에 연결해 보았습니다. 이 장에서는 버튼의 모양과 동작을 바꾸는 속성, 그리고 `clicked` 말고도 어떤 시그널이 있는지 살펴봅니다.

## 10.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>autoRepeat</b> | 버튼을 누르고 있을 시, 연속적으로 clicked 이벤트 발생 | `setAutoRepeat(True)` |
| <b>checkable</b> | toggle 버튼 구현 | `setCheckable(True)` |
| <b>checked</b> | checkable인 경우 버튼이 눌린 모양으로 표시 | `setChecked(True)`, `isChecked()` |
| <b>default</b> | enter 키를 누를 시 clicked 이벤트 발생 → 추후 다이얼로그에서 다룸 | `setDefault(True)` |
| <b>enabled</b> | 버튼의 enable / disable 상태 | `setEnabled(False)` |
| <b>flat</b> | flat 모양의 버튼 생성 | `setFlat(True)` |
| <b>shortcut</b> | 버튼의 단축키 생성 → 단축키 누를 시 clicked 시그널 발생 | `setShortcut('Ctrl+P')` |
| <b>(text)</b> | 버튼 위의 글자 (4장) | `setText('글자')`, `text()` |

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>toggle(토글) 버튼</b> — 한 번 누르면 눌린 채로 있고, 다시 누르면 올라오는 버튼. 전등 스위치처럼 켜짐/꺼짐 두 상태를 가집니다.
> - <b>flat 버튼</b> — 테두리가 없어 평평하게 보이는 버튼. 글자만 보이지만 누르면 똑같이 동작합니다.
> - <b>단축키(shortcut)</b> — 마우스로 누르는 대신 키보드로 버튼을 누르게 해 주는 키 조합.

> [!TIP]
> <b>더 알아보기</b>
>
> - autoRepeat는 버튼을 누르고 약 0.3초 뒤부터 0.1초 간격으로 반복됩니다(기본값: autoRepeatDelay 300ms, autoRepeatInterval 100ms). 숫자를 계속 올리는 '+' 버튼에 어울립니다.
> - 버튼 글자에 `&`를 넣어 `QPushButton('&Download')`처럼 쓰면 D에 밑줄이 그어지고 <kbd>Alt</kbd>+<kbd>D</kbd>가 단축키가 됩니다.
> - `setChecked()`는 checkable이 True인 버튼에서만 효과가 있습니다.

## 10.3 ③ 코드 예제 1 — QPushButton의 속성

"[예제 1] QPushButton의 속성을 파악해 본다." 속성을 하나씩 다르게 준 버튼 여섯 개를 놓고, 각 버튼의 clicked 시그널에 해당 버튼 눌림을 표시하기 위한 slot을 연결합니다.

| 버튼 | objectName | 설정한 속성과 설명 |
|---|---|---|
| push button | `btnPush` | shortcut : Ctrl+P |
| enabled | `btnDisable` | disable → 버튼이 동작하지 않음 |
| flat | `btnFlat` | flat 버튼 |
| checkable | `btnCheckable` | toggle 동작 |
| autoRepeat | `btnAutoRepeat` | 누르고 있는 동안 clicked 이벤트 연속 발생 |
| default | `btnDefault` | Enter를 눌러도 반응 없음 → 추후 Dialog에서 다룸 |

🖼️ <b>화면 구성 — ex17_button_props / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 400 × 130 · windowTitle: <b>QPushButton의 속성</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| btnPush | QPushButton | text: <b>push button</b> · geometry: (20, 20, 110, 35) |
| btnDisable | QPushButton | text: <b>enabled</b> · geometry: (145, 20, 110, 35) |
| btnFlat | QPushButton | text: <b>flat</b> · geometry: (270, 20, 110, 35) |
| btnCheckable | QPushButton | text: <b>checkable</b> · geometry: (20, 70, 110, 35) |
| btnAutoRepeat | QPushButton | text: <b>autoRepeat</b> · geometry: (145, 70, 110, 35) |
| btnDefault | QPushButton | text: <b>default</b> · geometry: (270, 70, 110, 35) |

📄 <b>[ex17_button_props / Main.py](../examples/ex17_button_props/Main.py)</b>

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

        # 속성 설정 ------------------------------------------------
        self.btnPush.setShortcut('Ctrl+P')          # 단축키
        self.btnDisable.setEnabled(False)           # 동작하지 않는 버튼
        self.btnFlat.setFlat(True)                  # 테두리 없는 버튼
        self.btnCheckable.setCheckable(True)        # toggle 버튼
        self.btnAutoRepeat.setAutoRepeat(True)      # 누르고 있으면 반복
        self.btnDefault.setDefault(True)            # 기본 버튼

        # 각 버튼의 clicked 시그널에 슬롯 연결 ---------------------
        self.btnPush.clicked.connect(self.btnPush_clicked)
        self.btnDisable.clicked.connect(self.btnDisable_clicked)
        self.btnFlat.clicked.connect(self.btnFlat_clicked)
        self.btnCheckable.clicked.connect(self.btnCheckable_clicked)
        self.btnAutoRepeat.clicked.connect(self.btnAutoRepeat_clicked)
        self.btnDefault.clicked.connect(self.btnDefault_clicked)

    def btnPush_clicked(self):
        print("btnPush_clicked")

    def btnDisable_clicked(self):
        print("btnDisable_clicked")

    def btnFlat_clicked(self):
        print("btnFlat_clicked")

    def btnCheckable_clicked(self):
        print("btnCheckable_clicked")

    def btnAutoRepeat_clicked(self):
        print("btnAutoRepeat_clicked")

    def btnDefault_clicked(self):
        print("btnDefault_clicked")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

#### ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 20 | 보통 버튼에 `setShortcut('Ctrl+P')`로 단축키를 달았다. 창이 선택된 상태에서 <kbd>Ctrl</kbd>+<kbd>P</kbd>를 누르면 버튼을 클릭한 것과 같다. |
| 21 | `setEnabled(False)` — 흐리게 표시되고 눌러도 시그널이 발생하지 않는다. |
| 22 | `setFlat(True)` — 테두리가 없는 버튼. |
| 23 | `setCheckable(True)` — 누를 때마다 눌림/올라옴이 바뀌는 toggle 버튼. |
| 24 | `setAutoRepeat(True)` — 마우스 버튼을 누르고 있으면 clicked가 계속 발생한다. |
| 25 | `setDefault(True)` — 기본 버튼으로 표시되어 테두리가 강조된다. Enter 키로 눌리는 동작은 다이얼로그(대화 상자)에서 의미가 있으므로 이 창에서는 반응이 없다. |
| 28\~33 | 여섯 버튼의 `clicked`를 각각의 슬롯에 연결한다. |
| 35\~51 | 슬롯들. 어느 버튼이 눌렸는지 터미널에 출력한다. |

#### ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex17_button_props.png" width="396" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex17_button_props_b.png" width="396" alt="checkable 버튼을 한 번 누른 뒤"><br><sub>checkable 버튼을 한 번 누른 뒤</sub></td>
</tr>
</table>

<p align="center"><sub>enabled 버튼은 흐리게, flat 버튼은 테두리 없이, default 버튼은 테두리가 강조되어 보인다. checkable 버튼은 눌린 채로 남는다.</sub></p>

버튼을 차례로 눌렀을 때의 터미널 출력입니다(`#`으로 시작하는 줄은 어떤 동작을 했는지 설명하려고 덧붙인 것입니다). 사용할 수 없는 버튼은 눌러도 아무것도 출력되지 않습니다. autoRepeat 버튼을 누르고 있으면 `btnAutoRepeat_clicked`가 여러 줄 연달아 출력됩니다.

<b>실행 결과 (터미널 출력)</b>

```text
# push button 클릭
btnPush_clicked
# enabled(사용 안 함) 버튼 클릭
# flat 클릭
btnFlat_clicked
# checkable 클릭
btnCheckable_clicked
# default 클릭
btnDefault_clicked
```

## 10.4 코드 예제 2 — QPushButton의 시그널

"[예제2] QPushButton이 생성하는 주요 시그널을 파악해 본다."

| 시그널 | 내용 |
|---|---|
| <b>`clicked(bool)`</b> | • 버튼이 클릭, 포커스 상태에서 enter, space, shortcut 키를 누를 때 발생<br>• Boolean 값으로 버튼의 눌림 상태를 전달<br>• checkable 버튼일 경우 bool 값 유효 → checkable이 아니면 False 전달 |
| <b>`pressed()`</b> | 버튼을 누를 때 발생 |
| <b>`released()`</b> | 버튼을 뗄 때 발생 |
| <b>`toggled(bool)`</b> | 버튼이 checkable일 경우 클릭 시 발생 → clicked(bool)과 동일 |

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>bool(Boolean, 불)</b> — 참(`True`) 또는 거짓(`False`) 두 가지 값만 가지는 자료형. `clicked(bool)`은 "clicked 시그널이 True/False 값 하나를 함께 전달한다"는 뜻입니다. 슬롯 함수에 인자를 하나 더 만들어 두면 그 값을 받을 수 있습니다.

이 예제는 보통 버튼(`btnPush`, shortcut Ctrl+P)과 checkable 버튼(`btnCheckable`)에 여러 시그널을 연결해 무엇이 언제 발생하는지 봅니다.

🖼️ <b>화면 구성 — ex18_button_signals / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 90 · windowTitle: <b>QPushButton의 시그널</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| btnPush | QPushButton | text: <b>push button</b> · geometry: (20, 25, 120, 35) |
| btnCheckable | QPushButton | text: <b>checkable</b> · geometry: (160, 25, 120, 35) |

📄 <b>[ex18_button_signals / Main.py](../examples/ex18_button_signals/Main.py)</b>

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

        self.btnPush.setShortcut('Ctrl+P')
        self.btnCheckable.setCheckable(True)

        # 일반 버튼의 시그널 4가지
        self.btnPush.pressed.connect(self.btnPush_Pressed)
        self.btnPush.released.connect(self.btnPush_Released)
        self.btnPush.toggled.connect(self.btnPush_Toggled)
        self.btnPush.clicked.connect(self.btnPush_Clicked)

        # checkable 버튼의 시그널 2가지
        self.btnCheckable.clicked.connect(self.btnCheckable_clicked)
        self.btnCheckable.toggled.connect(self.btnCheckable_Toggled)

    def btnPush_Pressed(self):
        print("btnPush_Pressed")

    def btnPush_Released(self):
        print("btnPush_Released")

    def btnPush_Toggled(self):
        print("btnPush_Toggled")

    def btnPush_Clicked(self, arg):
        print("btnPush_Clicked", arg)

    def btnCheckable_clicked(self, state):
        print("clicked state :", state)

    def btnCheckable_Toggled(self, state):
        print("toggled state :", state)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

#### 코드 해설

| 줄 | 설명 |
|---|---|
| 23\~26 | 보통 버튼의 네 시그널을 각각 연결한다. |
| 29\~30 | checkable 버튼의 `clicked`와 `toggled`를 연결한다. |
| 38\~39 | `btnPush_Toggled(self)` — 보통 버튼은 checkable이 아니므로 이 슬롯은 <b>한 번도 실행되지 않는다</b>. |
| 41\~42 | `btnPush_Clicked(self, arg)` — `arg`로 `clicked(bool)`이 전달한 값을 받는다. checkable이 아니므로 항상 False이다. |
| 44\~48 | `state`로 버튼의 눌림 상태를 받는다. 눌린 상태가 되면 True, 올라오면 False. |

#### 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex18_button_signals.png" width="300" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex18_button_signals_b.png" width="300" alt="checkable을 한 번 누른 뒤"><br><sub>checkable을 한 번 누른 뒤</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
# push button 클릭
btnPush_Pressed
btnPush_Released
btnPush_Clicked False
# checkable 클릭 (1번째)
toggled state : True
clicked state : True
# checkable 클릭 (2번째)
toggled state : False
clicked state : False
```

출력에서 알 수 있는 것을 정리하면 다음과 같습니다.

- 보통 버튼을 한 번 클릭하면 <b>pressed → released → clicked</b> 순서로 시그널이 발생한다.
- 보통 버튼에서는 `toggled`가 발생하지 않고, `clicked`가 전달하는 값은 False이다.
- checkable 버튼을 클릭하면 <b>toggled → clicked</b> 순서로 발생하고, 둘 다 같은 상태 값(True → False → …)을 전달한다.

> [!TIP]
> <b>더 알아보기 — clicked와 toggled, 무엇을 쓸까?</b>
>
> - `clicked`는 사용자가 버튼을 눌렀을 때 발생합니다. 코드에서 `setChecked()`로 상태를 바꿀 때는 발생하지 않습니다.
> - `toggled`는 눌림 상태가 <i>바뀔 때마다</i> 발생합니다. 사용자가 눌러도, 코드에서 `setChecked()`로 바꿔도 발생합니다.
> - 그래서 "눌렸다"는 사실이 중요하면 `clicked`, "켜짐/꺼짐 상태"가 중요하면 `toggled`를 씁니다.

> [!TIP]
> <b>더 알아보기 — 슬롯이 값을 받지 않아도 됩니다</b>
>
> 예제 1의 슬롯은 `def btnPush_clicked(self):`처럼 인자가 없는데도 `clicked(bool)`에 연결되어 잘 동작했습니다. PyQt는 슬롯이 값을 받지 않도록 만들어져 있으면 값을 빼고 호출해 줍니다. 값이 필요할 때만 `(self, state)`처럼 인자를 추가하면 됩니다.

## 10.5 ⑥ 자주 하는 실수

#### ❌ ① 보통 버튼에서 toggled를 기다린다 / isChecked()가 항상 False이다

`toggled` 시그널과 `isChecked()`는 checkable 버튼에서만 의미가 있습니다. `setCheckable(True)`를 먼저 해 줍니다.

#### ❌ ② setText()로 글자를 바꿨더니 단축키가 사라졌다

버튼의 글자를 바꾸면 이전에 `setShortcut()`으로 정한 단축키가 지워집니다(실행해서 확인). 글자를 바꾼 뒤에 `setShortcut()`을 다시 불러 줍니다.

#### ❌ ③ 슬롯의 인자 개수가 맞지 않는다

`pressed()`, `released()`는 값을 전달하지 않습니다. 여기에 `def slot(self, state):`처럼 값을 받는 슬롯을 연결하면 버튼을 누르는 순간 아래와 같은 오류가 납니다. 시그널 표의 괄호 안을 보고 인자 개수를 맞춥니다.

<b>터미널 출력</b>

```text
TypeError: Form.slot() missing 1 required positional argument: 'state'
```

#### ❌ ④ Enter 키를 눌러도 default 버튼이 눌리지 않는다

default 속성은 다이얼로그에서 동작합니다. 일반 창에서는 버튼에 포커스를 둔 뒤 <kbd>Space</kbd> 키를 누르거나 단축키를 사용합니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - `ex17`에서 `btnCheckable_clicked`가 `self.btnCheckable.isChecked()`의 값도 함께 출력하게 바꿔 보세요.
> - `ex17`에서 checkable 버튼이 눌린 상태일 때만 push button을 쓸 수 있게 해 보세요. (힌트: `toggled` 시그널을 `self.btnPush.setEnabled`에 바로 연결할 수 있습니다.)

> <b>📌 10장 핵심 정리</b>
>
> - QPushButton은 명령을 내리는 버튼이다. 속성: autoRepeat, checkable, checked, default, enabled, flat, shortcut.
> - 시그널: `clicked(bool)`, `pressed()`, `released()`, `toggled(bool)`.
> - 클릭 한 번에 pressed → released → clicked 순서로 발생한다. checkable 버튼은 toggled → clicked.
> - 슬롯에 인자를 하나 더 두면 `clicked(bool)`·`toggled(bool)`이 전달하는 True/False를 받을 수 있다.

===================================================== CH 11

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 9장](ch09_line.md) &nbsp;|&nbsp; [11장 →](ch11_qcheckbox.md)
