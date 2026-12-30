[📚 목차](../README.md) &nbsp;|&nbsp; [← 28장](ch28_event-handler.md) &nbsp;|&nbsp; [30장 →](ch30_subclassing.md)

# 29장 Event Filter — 다른 Widget의 Event 가로채기

> <b>🎯 이 장에서 배우는 것</b>
>
> - event filter의 역할과 등록 방법(installEventFilter)
> - eventFilter() 메서드를 쓰는 방법과 True / False 리턴의 뜻
> - Plain Text Edit의 Insert 키를 처리하고, 버튼의 클릭을 막는 예제

## 29.1 ① 역할과 사용 목적

28장의 방법(handler 재정의)은 <b>내가 만든 클래스</b>의 Event만 처리할 수 있습니다. Designer로 올려놓은 `txtEditor`(Plain Text Edit)의 `keyPressEvent`는 Form의 것이 아니므로 Form에서 재정의할 수 없습니다. Event를 사용자가 직접 처리하는 방법은 두 가지입니다.

| 방법 | 내용 | 배우는 곳 |
|---|---|---|
| <b>event filter의 등록</b> | event filter를 등록하면 object가 처리하기 전에 event filter가 먼저 Event를 받는다 | 29장 |
| <b>특정 event handler를 오버라이딩</b> | Widget을 물려받은 새 클래스를 만들어 handler를 재정의한다(subclassing) | 28장, 30장 |

<b>Event Filter</b>는 다른 object로 전달되는 Event를 가로채는 것을 가능하게 합니다. 대상 객체보다 <b>먼저</b> Event를 받으므로, 필요에 따라 Event를 검사하고 없앨 수 있습니다.

## 29.2 ② 주요 함수

| 함수 | 내용 |
|---|---|
| <b>대상.installEventFilter(감시자)</b> | 대상 객체에 event filter를 설정한다. 이후 대상에게 가는 모든 Event가 먼저 감시자의 `eventFilter()`로 전달된다 |
| <b>대상.removeEventFilter(감시자)</b> | event filter를 해제한다 |
| <b>eventFilter(self, obj, event)</b> | 감시자 쪽에 작성하는 메서드. 발생한 Event에 대해, 원래 받을 객체(`obj`)와 Event(`event`)가 전달된다. True 또는 False를 리턴해야 한다 |

| 리턴 값 | 뜻 |
|---|---|
| <b>False</b> | 해당 Event의 추가적인 처리를 허용 → 대상 객체로 Event가 전송된다 (평소대로 동작) |
| <b>True</b> | 해당 Event 처리를 중지 → 대상 객체와 다른 event filter도 그 Event를 받지 못한다 (<b>Event가 사라진다</b>) |

`QApplication` 객체에 event filter를 설치할 수도 있습니다. 이렇게 하면 application 전체의 모든 Event를 걸러 낼 수 있지만, 모든 Event가 filter를 한 번씩 거치므로 Event 전달 속도를 늦출 수 있습니다.

```python
w = Form()
app.installEventFilter(w)      # app 전체에 filter 설정
w.show()
```

## 29.3 ③ 코드 예제

"[예제1] 다음 프로그램을 통해 event filter의 사용법을 이해하라."

- QPlainTextEdit Widget에 event filter를 설치하여 KeyPress Event를 걸러 낸다. Insert 키를 누르면 수정/삽입 모드를 바꾼다.
- QPushButton Widget에 event filter를 설치하여 `clicked` 시그널 발생을 차단한다.

🖼️ <b>화면 구성 — ex49_event_filter / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 240 · windowTitle: <b>MainWindow</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;txtEditor | QPlainTextEdit |   |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;pushButton | QPushButton | text: <b>OK</b> |
| │&nbsp;└&nbsp;label | QLabel | text: <b>TextLabel</b> |

📄 <b>[ex49_event_filter / Main.py](../examples/ex49_event_filter/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtCore import Qt, QEvent, pyqtSignal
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
    ins_signal = pyqtSignal(bool)

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.txtEditor.installEventFilter(self)
        self.pushButton.installEventFilter(self)
        self.ins_signal.connect(self.changeIns)

        self.pushButton.clicked.connect(self.func)

    def eventFilter(self, obj, event):
        if obj == self.pushButton:
            if event.type() == QEvent.MouseButtonPress or \
                    event.type() == QEvent.MouseButtonRelease:
                return True
        if obj == self.txtEditor:
            if event.type() == QEvent.KeyPress and event.key() == Qt.Key_Insert:
                self.ins_signal.emit(self.txtEditor.overwriteMode())
                # self.changeIns(self.txtEditor.overwriteMode())
        return False

    def changeIns(self, state):
        self.txtEditor.setOverwriteMode(not state)
        print('Key Event : overwriteMode =', not state)

    def func(self):
        self.label.setText('button click')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 29.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 2 | Event의 종류를 나타내는 `QEvent`, 키 코드를 나타내는 `Qt`, 사용자 정의 시그널을 위한 `pyqtSignal`(27장)을 import한다. |
| 16 | bool 값 하나를 전달하는 사용자 정의 시그널 `ins_signal`. 클래스 변수로 만든다. |
| 22\~23 | <b>event filter 설정.</b> 두 Widget에 filter를 설치한다. 감시자는 `self`(Form)이므로, 두 Widget으로 가는 Event는 먼저 Form의 `eventFilter()`로 온다. |
| 24 | `ins_signal`에 대한 슬롯 설정. |
| 26 | 버튼의 `clicked`를 `func`에 연결한다. filter 때문에 마우스로는 이 슬롯이 실행되지 않는 것을 확인하려는 것이다. |
| 28 | `eventFilter` 메서드는 각각의 Widget에 만들지 않고 <b>Main Window 객체의 메서드를 오버라이드</b>한다. `obj`는 Event를 원래 받을 객체, `event`는 Event 객체이다. |
| 29\~32 | pushButton의 Event 처리. Event type이 마우스 누름이거나 뗌이면 True를 리턴한다. True 리턴으로 Event 전파가 안 되므로 버튼은 눌린 줄도 모르고, `clicked`도 나오지 않는다. 줄 끝의 `\`는 한 줄이 길어 다음 줄로 이어 쓴다는 표시이다. |
| 33\~35 | txtEditor의 Event 처리. 키 누름이면서 그 키가 Insert이면, 현재의 겹쳐쓰기 상태(`overwriteMode()`)를 실어 `ins_signal`을 발생시킨다. 이 시그널은 Text Edit Widget에서 발생한 것이 아니라 Form이 만들어 내보내는 것이다. |
| 36 | 시그널을 거치지 않고 슬롯 함수를 직접 불러도 결과는 같다(주석 처리된 줄). |
| 37 | 그 밖의 모든 Event는 False를 리턴해 원래대로 처리되게 한다. <b>이 줄을 빠뜨리면 안 된다</b>(29.6절). |
| 39\~41 | 슬롯. 전달받은 현재 상태를 뒤집어(`not state`) `setOverwriteMode()`에 넣는다. |

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>삽입 모드 / 수정(겹쳐쓰기) 모드</b> — 삽입 모드에서는 입력한 글자가 커서 자리에 끼어들고 뒤의 글자가 밀립니다. 수정(overwrite) 모드에서는 입력한 글자가 커서 자리의 글자를 덮어씁니다. Plain Text Edit의 `overwriteMode` 속성이 True이면 수정 모드입니다.

## 29.5 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex49_event_filter_b.png" width="300" alt="Insert 키를 누른 뒤 &#x27;XY&#x27;를 입력 (수정 모드)"><br><sub>Insert 키를 누른 뒤 &#x27;XY&#x27;를 입력 (수정 모드)</sub></td>
<td align="center" valign="bottom"><img src="../images/ex49_event_filter_c.png" width="300" alt="Insert를 한 번 더 누르고 &#x27;Z&#x27; 입력 (삽입 모드)"><br><sub>Insert를 한 번 더 누르고 &#x27;Z&#x27; 입력 (삽입 모드)</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
# OK 버튼을 마우스로 클릭
  label : TextLabel
# 편집기에서 Insert 키
Key Event : overwriteMode = True
# 편집기에서 Insert 키 (한 번 더)
Key Event : overwriteMode = False
# OK 버튼에 포커스를 두고 Space 키
  label : button click
```

- 편집기에 `abcdef`를 입력하고 커서를 맨 앞에 둔 다음 Insert 키를 누르면 수정 모드가 됩니다. 이때 `XY`를 입력하면 `ab`가 덮어써져 `XYcdef`가 됩니다. 수정 모드에서는 커서가 글자 하나를 덮는 네모 모양으로 바뀝니다.
- Insert를 한 번 더 누르면 삽입 모드로 돌아와, `Z`를 입력하면 끼어들어 `XYZcdef`가 됩니다.
- OK 버튼은 마우스로 눌러도 눌린 모양이 되지 않고 Label도 `TextLabel` 그대로입니다. 클릭 Event가 버튼에 도달하지 못했기 때문입니다.
- 다만 filter가 막은 것은 <b>마우스 Event뿐</b>입니다. 버튼에 포커스를 두고 Space 키를 누르면 키보드 Event는 그대로 전달되어 `clicked`가 발생하고 Label이 `button click`으로 바뀝니다(실행해서 확인).

## 29.6 ⑥ 자주 하는 실수

#### ❌ ① eventFilter의 마지막에 return False를 빼먹는다

`eventFilter()`는 조건에 맞지 않는 Event에도 반드시 True나 False를 돌려줘야 합니다. 마지막의 `return False`가 없으면 Python이 `None`을 돌려주고, 프로그램을 실행하자마자 `TypeError: invalid result from Form.eventFilter()`가 계속 나옵니다.

#### ❌ ② installEventFilter를 하지 않았다

`eventFilter()`만 만들어서는 아무 일도 일어나지 않습니다. 감시할 Widget마다 `대상.installEventFilter(self)`를 해야 합니다.

#### ❌ ③ 모든 Event에 True를 리턴한다

`if obj == self.txtEditor: return True`처럼 Event 종류를 가리지 않고 True를 돌려주면 그 Widget은 그리기 Event조차 받지 못해 화면에 나타나지 않거나 전혀 반응하지 않습니다. `event.type()`으로 필요한 Event만 골라서 막습니다.

#### ❌ ④ event.key()를 키 Event가 아닌 Event에 쓴다

`key()`는 QKeyEvent에만 있습니다. `event.type() == QEvent.KeyPress`를 먼저 확인하지 않고 `event.key()`를 부르면 다른 Event가 왔을 때 `AttributeError`가 납니다. 예제 34번째 줄처럼 `and`의 앞쪽에서 type을 먼저 검사합니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - 30\~32번째 줄을 지우고 실행해서 버튼이 다시 마우스로 눌리는지 확인해 보세요.
> - `changeIns`에서 현재 모드를 `self.label`에 '수정 모드' / '삽입 모드'로 표시해 보세요.
> - 편집기에서 Enter 키(`Qt.Key_Return`)를 눌러도 줄이 바뀌지 않게 막아 보세요.

> <b>📌 29장 핵심 정리</b>
>
> - `대상.installEventFilter(self)`로 설치하면, 대상에게 가는 Event가 먼저 `self.eventFilter(obj, event)`로 온다.
> - `obj`로 어느 Widget의 Event인지, `event.type()`으로 어떤 Event인지 가려낸다.
> - True를 리턴하면 Event가 거기서 끝나고, False를 리턴하면 원래 Widget에 전달된다. 마지막 줄은 항상 `return False`.

===================================================== CH 30

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 28장](ch28_event-handler.md) &nbsp;|&nbsp; [30장 →](ch30_subclassing.md)
