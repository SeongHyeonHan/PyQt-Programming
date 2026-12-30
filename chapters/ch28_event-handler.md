[📚 목차](../README.md) &nbsp;|&nbsp; [← 27장](ch27_pyqtsignal.md) &nbsp;|&nbsp; [29장 →](ch29_event-filter.md)

# 28장 Event System — 이벤트와 Event Handler

> <b>🎯 이 장에서 배우는 것</b>
>
> - Event가 무엇이고, 발생해서 Widget에 전달되기까지의 과정
> - Event와 시그널/슬롯의 차이
> - Event Handler를 재정의(override)해서 마우스·키보드·창 닫기를 직접 처리하는 방법
> - event의 accept()와 ignore(), 부모 Widget으로의 전파

## 28.1 Event란 무엇인가

지금까지는 "버튼을 누르면 `clicked` 시그널이 나온다"에서 출발했습니다. 이 장에서는 한 단계 더 들어가, 그 시그널이 <b>어디에서 만들어지는지</b>를 봅니다. 출발점은 다음 질문입니다.

"PlainTextEdit에서 Insert(ins) 키를 누르면 삽입/수정 모드가 바뀌는가? 바뀌지 않는다면 어떻게 해야 하는가?"

실행해 보면 Plain Text Edit는 Insert 키를 눌러도 아무 변화가 없습니다(직접 확인: 누른 뒤에도 `overwriteMode()`가 False). 이 기능이 필요하면 <b>Insert 키가 눌렸다는 사실을 우리가 직접 받아서 처리</b>해야 합니다. 그런데 Plain Text Edit에는 "Insert 키가 눌렸다"는 시그널이 없습니다. 이럴 때 쓰는 것이 Event입니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>Event(이벤트)</b> — 프로그램 안에서, 또는 프로그램이 알아야 하는 바깥 활동의 결과로 발생한 일. 키보드를 누름, 마우스 클릭, 시간이 경과됨, Widget이 다시 그려져야 함 등이 모두 Event입니다.
>
> <b>Event Handler(이벤트 핸들러)</b> — Event를 처리하는 함수. 이름이 `mousePressEvent`, `keyPressEvent`처럼 `…Event`로 끝납니다.
>
> <b>override(재정의, 오버라이딩)</b> — 물려받은 클래스에 이미 있는 메서드를, 같은 이름으로 다시 만들어 내 것으로 바꾸는 일.

- Qt에서 Event는 `QEvent` class에서 파생된 객체로 표현됩니다. 마우스는 `QMouseEvent`, 키보드는 `QKeyEvent`, 창 닫기는 `QCloseEvent`입니다.
- `QObject`를 물려받은 모든 객체(주로 Widget)는 Event를 받아서 처리할 수 있습니다.

## 28.2 Event가 전달되는 과정

마우스로 버튼을 누르는 순간부터 `pressed` 시그널이 나올 때까지의 과정입니다.

<p align="center">
<img src="../images/fig07.png" width="810" alt="Event가 처리되는 과정. 시그널은 맨 마지막 단계에서, event handler 안에서 만들어진다.">
<br><sub>Event가 처리되는 과정. 시그널은 맨 마지막 단계에서, event handler 안에서 만들어진다.</sub>
</p>

③의 event loop는 2장에서 본 `app.exec_()`입니다. 그 안에서는 아래와 같은 일이 프로그램이 끝날 때까지 되풀이됩니다.

```text
while (프로그램이 실행 중인 동안)
{
    while (event queue 가 비어 있지 않은 동안)
        다음 event 를 꺼내 대상 객체에 전달한다;     ← dispatch
    새 event 가 올 때까지 기다린다;
}
```

Event가 발생했을 때 Qt가 하는 일을 정리하면 다음과 같습니다.

- Event 발생 시 Qt는 `QEvent` 객체 또는 그 하위 클래스 객체를 생성한다.
- Event 대상 객체의 `event()` 메서드를 호출한다.
  - `event()`는 Event 자체를 처리하지 않고, 전달된 QEvent 객체에 따라 <b>특정 event handler를 호출</b>한다. 키보드 Event는 포커스를 가지고 있는 Widget의 handler가 호출된다.
  - 해당 Event가 accept(True)되었는지, ignore(False)되었는지 결과를 리턴한다.
  - Event가 ignore되면, 최상위 객체에 도달할 때까지 <b>부모에게 전파</b>된다.

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>포커스(focus)</b> — 지금 키보드 입력을 받는 Widget이 누구인가 하는 것. 입력 칸을 클릭하거나 Tab 키로 옮깁니다(5장 focusPolicy).
>
> <b>전파(propagation)</b> — Widget이 Event를 처리하지 않았을 때 그 Event가 부모 Widget에게 넘어가는 것.

## 28.3 Event와 시그널

### Event의 분류

| 종류 | 누가 만드는가 | 처리되는 때 |
|---|---|---|
| <b>Spontaneous event</b> | 윈도우 시스템(운영 체제)이 생성. Qt가 시스템 이벤트를 받아 처리한다. 마우스·키보드 입력이 여기에 속한다. | event queue에 들어갔다가 차례가 되면 |
| <b>Posted event</b> | Qt 또는 프로그램에서 생성 (`postEvent()`) | event queue에 들어갔다가 차례가 되면 |
| <b>Sent event</b> | Qt 또는 프로그램에서 생성 (`sendEvent()`) | queue를 거치지 않고 동기적으로 즉시 |

### Event와 시그널/슬롯의 차이

|   | Event | 시그널 / 슬롯 |
|---|---|---|
| <b>어디서 오는가</b> | 외부 요인에 의하여 생성되어 QApplication의 event loop로 전달된다 | 내부 클래스(객체) 간의 통신을 위하여 사용된다 |
| <b>받는 방법</b> | event handler를 재정의한다 | `시그널.connect(슬롯)` |
| <b>받는 쪽</b> | 그 Event의 대상 객체 하나 (처리하지 않으면 부모로 전파) | 연결한 슬롯 전부. 여러 개를 연결할 수 있다 |
| <b>주로 쓰는 때</b> | Widget을 <b>만들 때</b> (동작을 바꾸거나 새 Widget을 만들 때) | Widget을 <b>사용할 때</b> |

둘은 이어져 있습니다. Widget은 Event를 처리(handle)하고 나서 시그널을 방출하여, 그 Event가 발생했음을 바깥에 알립니다. 버튼을 클릭하면 Qt 내부에서 버튼의 event handler가 클릭을 처리하고 `clicked` 시그널을 방출하며, 우리 프로그램은 `.clicked.connect(slot)`으로 연결해 둔 슬롯이 호출되는 것으로 그 사실을 알게 됩니다.

## 28.4 Event Handler

`QWidget`에는 여러 개의 event handler가 미리 정의되어 있습니다. 처음에는 대부분 아무 일도 하지 않거나 기본 동작만 합니다. <b>Event를 직접 처리하려면 원하는 event handler를 재정의</b>합니다. 상위 클래스의 메서드와 같은 이름의 메서드를 내 클래스에 만들면, Qt는 내 메서드를 부릅니다.

<table>
<tr><th>event handler</th><th>불리는 때</th><th>전달되는 Event</th></tr>
<tr><td><b>mousePressEvent(event)</b></td><td>마우스 버튼을 눌렀을 때</td><td rowspan="4">QMouseEvent</td></tr>
<tr><td><b>mouseReleaseEvent(event)</b></td><td>마우스 버튼에서 손을 뗐을 때</td></tr>
<tr><td><b>mouseDoubleClickEvent(event)</b></td><td>더블 클릭했을 때</td></tr>
<tr><td><b>mouseMoveEvent(event)</b></td><td>마우스를 움직였을 때 (기본은 버튼을 누른 채 움직일 때만)</td></tr>
<tr><td><b>keyPressEvent(event)</b></td><td>키를 눌렀을 때</td><td rowspan="2">QKeyEvent</td></tr>
<tr><td><b>keyReleaseEvent(event)</b></td><td>키에서 손을 뗐을 때</td></tr>
<tr><td><b>closeEvent(event)</b></td><td>창을 닫으려고 할 때 (× 버튼, <code>close()</code>)</td><td>QCloseEvent</td></tr>
<tr><td><b>resizeEvent(event)</b></td><td>Widget의 크기가 바뀌었을 때</td><td>QResizeEvent</td></tr>
<tr><td><b>paintEvent(event)</b></td><td>Widget을 다시 그려야 할 때</td><td>QPaintEvent</td></tr>
</table>

handler가 받는 `event` 객체에서 자세한 정보를 꺼냅니다.

<table>
<tr><th>Event</th><th>함수</th><th>돌려주는 값</th></tr>
<tr><td rowspan="2"><b>QMouseEvent</b></td><td><code>button()</code></td><td>누른 버튼. <code>Qt.LeftButton</code>, <code>Qt.RightButton</code>, <code>Qt.MiddleButton</code></td></tr>
<tr><td><code>x()</code>, <code>y()</code>, <code>pos()</code></td><td>Event를 받은 Widget 안에서의 마우스 위치</td></tr>
<tr><td rowspan="2"><b>QKeyEvent</b></td><td><code>key()</code></td><td>누른 키의 코드. <code>Qt.Key_Insert</code>, <code>Qt.Key_Escape</code>, <code>Qt.Key_A</code> 등과 비교한다</td></tr>
<tr><td><code>text()</code></td><td>그 키로 입력되는 글자 (글자가 없는 키는 빈 문자열)</td></tr>
<tr><td rowspan="2"><b>모든 Event</b></td><td><code>type()</code></td><td>Event의 종류. <code>QEvent.MouseButtonPress</code>, <code>QEvent.KeyPress</code> 등</td></tr>
<tr><td><code>accept()</code>, <code>ignore()</code></td><td>&quot;내가 처리했다&quot; / &quot;처리하지 않았다&quot;를 표시한다</td></tr>
</table>

Event type의 전체 목록은 Qt 문서의 QEvent 항목(https://doc.qt.io/qt-5/qevent.html)에 있습니다.

## 28.5 코드 예제 — 마우스, 키보드, 창 닫기 처리

Main Window(Form)의 event handler 세 개를 재정의합니다. 창 안을 마우스로 누르면 버튼 종류와 위치를, 키를 누르면 그 키를 Label에 표시하고, 창을 닫으려 하면 먼저 물어봅니다.

🖼️ <b>화면 구성 — ex48_event_handler / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 320 × 150 · windowTitle: <b>Event Handler</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;lblMouse | QLabel | text: <b>마우스 : 창 안을 눌러 보세요</b> |
| └&nbsp;lblKey | QLabel | text: <b>키 : 아무 키나 눌러 보세요</b> |
| └&nbsp;pushButton | QPushButton | text: <b>PushButton</b> |

📄 <b>[ex48_event_handler / Main.py](../examples/ex48_event_handler/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtCore import Qt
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

    # 마우스 버튼을 눌렀을 때 Qt 가 불러 주는 event handler
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            name = '왼쪽'
        elif event.button() == Qt.RightButton:
            name = '오른쪽'
        else:
            name = '그 밖의'
        self.lblMouse.setText('마우스 : {} 버튼 ({}, {})'.format(name, event.x(), event.y()))

    # 키를 눌렀을 때 Qt 가 불러 주는 event handler
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()
        else:
            self.lblKey.setText('키 : {} (코드 {})'.format(event.text(), event.key()))

    # 창을 닫으려고 할 때 Qt 가 불러 주는 event handler
    def closeEvent(self, event):
        r = QMessageBox.question(self, '종료', '프로그램을 끝낼까요?',
                                 QMessageBox.Yes | QMessageBox.No)
        if r == QMessageBox.Yes:
            event.accept()      # 이벤트를 받아들인다 → 창이 닫힌다
        else:
            event.ignore()      # 이벤트를 무시한다 → 창이 닫히지 않는다


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 28.6 코드 해설

| 줄 | 설명 |
|---|---|
| 2 | `Qt.LeftButton`, `Qt.Key_Escape` 같은 값을 쓰기 위해 `Qt`를 import한다. |
| 16\~18 | `connect()`가 한 줄도 없다. event handler는 연결하는 것이 아니라, <b>정해진 이름으로 메서드를 만들어 두면</b> Qt가 알아서 부른다. |
| 21 | `mousePressEvent(self, event)` — 이름과 인자의 개수를 그대로 지켜야 한다. `event`로 QMouseEvent 객체가 들어온다. |
| 22\~27 | `event.button()`으로 어느 버튼인지 알아낸다. |
| 28 | `event.x()`, `event.y()`는 Form의 왼쪽 위를 (0, 0)으로 한 마우스 위치이다. |
| 31\~35 | `keyPressEvent`. Esc 키(`Qt.Key_Escape`)이면 `self.close()`로 창을 닫고, 다른 키면 글자와 키 코드를 표시한다. |
| 38 | `closeEvent`는 × 버튼을 누르거나 `close()`를 부르면 호출된다. 33번째 줄의 `close()`도 이 handler를 거친다. |
| 39\~40 | 24장의 `QMessageBox.question()`으로 정말 끝낼지 묻는다. |
| 41\~44 | `event.accept()`는 이 Event를 받아들인다는 뜻으로, 창이 닫힌다. `event.ignore()`는 무시한다는 뜻으로, <b>창이 닫히지 않는다</b>. |

## 28.7 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex48_event_handler.png" width="320" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex48_event_handler_b.png" width="320" alt="빈 곳을 오른쪽 클릭하고 a 키를 누른 뒤"><br><sub>빈 곳을 오른쪽 클릭하고 a 키를 누른 뒤</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
# Label 위를 왼쪽 클릭 → 마우스 : 왼쪽 버튼 (49, 19)
# PushButton 을 클릭 → (바뀌지 않음) 마우스 : 왼쪽 버튼 (49, 19)
# 빈 곳을 오른쪽 클릭 → 마우스 : 오른쪽 버튼 (5, 5)
# a 키 → 키 : a (코드 65)
# 버튼에 포커스가 있을 때 Space 키 → (바뀌지 않음) 키 : a (코드 65)
# Esc 키
  [질문 창] 프로그램을 끝낼까요? → No 선택
  창이 그대로 열려 있음 : True
# Esc 키
  [질문 창] 프로그램을 끝낼까요? → Yes 선택
  창이 닫힘 : True
```

위 출력은 프로그램을 실행해 차례로 조작하며 확인한 내용입니다(`#` 줄은 한 동작). 여기에서 Event의 <b>전파</b>를 볼 수 있습니다.

| 동작 | 결과 | 이유 |
|---|---|---|
| Label 위를 클릭 | Form의 `mousePressEvent`가 불린다 | Label은 마우스 Event를 처리하지 않고 ignore한다 → 부모(centralwidget) → 그 부모(Form)로 전파된다 |
| PushButton을 클릭 | Form의 handler가 불리지 <b>않는다</b> | 버튼이 마우스 Event를 직접 처리(accept)했으므로 전파되지 않는다 |
| 버튼에 포커스가 있을 때 a 키 | Form의 `keyPressEvent`가 불린다 | 버튼은 글자 키를 쓰지 않으므로 ignore → 부모로 전파 |
| 버튼에 포커스가 있을 때 Space 키 | Form의 handler가 불리지 <b>않는다</b> | Space는 버튼을 누르는 키라서 버튼이 처리한다 |

Label을 클릭했을 때 좌표가 Label 안의 위치가 아니라 Form 기준으로 나오는 것도, Event가 Form까지 전파되면서 위치가 받는 Widget 기준으로 바뀌기 때문입니다.

## 28.8 자주 하는 실수

#### ❌ ① handler 이름의 철자나 대소문자가 다르다

`mousepressEvent`, `keyPressevent`, `mousePressedEvent`처럼 이름이 조금이라도 다르면 오류는 나지 않고 <b>그냥 한 번도 불리지 않습니다</b>. Qt가 찾는 것은 정확히 그 이름의 메서드이기 때문입니다. 동작하지 않을 때는 이름부터 확인합니다.

#### ❌ ② event 인자를 빼먹는다

`def mousePressEvent(self):`처럼 쓰면 클릭하는 순간 `TypeError: mousePressEvent() takes 1 positional argument but 2 were given`이 납니다. Qt는 항상 Event 객체를 넘겨 주므로 `(self, event)`로 받아야 합니다.

#### ❌ ③ 키를 눌러도 keyPressEvent가 불리지 않는다

키보드 Event는 <b>포커스가 있는 Widget</b>에게 먼저 갑니다. 포커스가 Line Edit나 Plain Text Edit에 있으면 글자 키는 그 Widget이 처리하므로 Form까지 오지 않습니다. 특정 Widget이 받는 키를 가로채려면 29장의 event filter를 씁니다.

#### ❌ ④ closeEvent에서 accept()도 ignore()도 하지 않고 창이 안 닫히길 기대한다

닫기 Event는 처음부터 accept된 상태로 전달됩니다. 닫히지 않게 하려면 반드시 `event.ignore()`를 불러야 합니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - `mouseDoubleClickEvent(self, event)`를 추가해서 더블 클릭하면 Label에 '더블 클릭'이라고 표시해 보세요.
> - `mouseReleaseEvent`를 추가해서 버튼에서 손을 뗀 위치도 표시해 보세요.
> - `closeEvent`의 `event.ignore()`를 지우고 No를 눌러 보세요. 창은 어떻게 되나요?

> <b>📌 28장 핵심 정리</b>
>
> - Event는 마우스·키보드 같은 외부 요인으로 생겨 event queue에 들어가고, event loop(`app.exec_()`)가 대상 Widget의 `event()`로 전달한다. `event()`는 종류에 맞는 event handler를 부른다.
> - event handler는 `mousePressEvent(self, event)`처럼 정해진 이름으로 재정의한다. `connect()`는 필요 없다.
> - 처리하지 않은(ignore) Event는 부모 Widget으로 전파된다.
> - 시그널은 Widget이 Event를 처리한 뒤 그 사실을 알리려고 방출하는 것이다. 시그널은 Widget을 사용할 때, Event는 Widget을 만들 때 유용하다.

===================================================== CH 29

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 27장](ch27_pyqtsignal.md) &nbsp;|&nbsp; [29장 →](ch29_event-filter.md)
