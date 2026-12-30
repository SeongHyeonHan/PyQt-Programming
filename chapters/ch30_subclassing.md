[📚 목차](../README.md) &nbsp;|&nbsp; [← 29장](ch29_event-filter.md) &nbsp;|&nbsp; [31장 →](ch31_qthread.md)

# 30장 Subclassing과 Widget 승격 — 나만의 Widget 만들기

> <b>🎯 이 장에서 배우는 것</b>
>
> - subclassing(상속)으로 기존 Widget을 고쳐 새 Widget을 만드는 방법
> - event handler를 오버라이딩할 때 기본 handler를 불러 줘야 하는 이유
> - Designer의 '승격' 기능으로 내가 만든 Widget을 화면에 올리는 방법

## 30.1 ① Subclassing이란

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>Subclassing(서브클래싱)</b> — 기존 클래스를 기반으로 새로운 클래스를 만드는 과정. class 상속이라 부르기도 합니다. 하위 class가 상위 class의 코드를 다시 쓸 수 있습니다.

사실 이미 써 온 방법입니다. 우리의 `Form` class도 `QMainWindow` class를 subclassing하여 만든 것입니다.

```python
class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
```

같은 방법을 버튼 같은 Widget에도 쓸 수 있습니다. 일반적인 subclassing 방법은 다음과 같습니다.

1. 특정 Widget을 subclassing하여, 작성하고자 하는 Widget class를 생성한다.
2. subclassing된 Widget에 메서드 오버라이드 및 사용자 메서드를 작성한다.
3. subclassing된 Widget을 이용하여 프로그램을 작성한다.

```python
class myButton(QPushButton):
    def __init__(self, parent=None):
        super().__init__(parent)
```

Widget의 class는 Main.py와 다른 파일(`myButton.py`)에 만듭니다. `parent=None`은 25장의 Dialog와 같은 뜻으로, 이 버튼을 올려놓을 부모 Widget을 받아 그대로 QPushButton에 넘깁니다.

## 30.2 ② 코드 예제 1 — 색이 바뀌는 버튼

"[예제1-1] 다음 코드를 분석하라." myButton은 초기에 노란색, 누르면(press) 적색, 떼면(release) 녹색이 되고, 클릭 횟수를 센다. 옆에는 비교를 위한 일반 PushButton을 둔다.

📄 <b>[ex50_subclass_button / myButton.py](../examples/ex50_subclass_button/myButton.py)</b>

```python
from PyQt5.QtWidgets import QPushButton


class myButton(QPushButton):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("background-color: rgb(255, 255, 0);")
        self.clickCount = 0

    def mousePressEvent(self, event):
        self.setStyleSheet("background-color: rgb(255, 0, 0);")

    def mouseReleaseEvent(self, event):
        self.setStyleSheet('background-color: rgb(0, 255, 0);')
        self.clickCount = self.clickCount + 1

    def getCount(self):
        return self.clickCount
```

| 줄 | 설명 |
|---|---|
| 4 | `QPushButton`을 물려받은 새 class `myButton`. QPushButton의 모든 기능(글자, 시그널, 속성)을 그대로 가진다. |
| 5\~6 | 부모 Widget을 받아 QPushButton의 `__init__`에 넘긴다. |
| 7 | 처음 배경색을 노란색으로 한다(5장 styleSheet). |
| 8 | 클릭 횟수를 저장할 변수. QPushButton에는 없는, <b>내가 추가한 데이터</b>이다. |
| 10\~11 | <b>event 오버라이딩.</b> 마우스를 누르면 적색으로 바꾼다. |
| 13\~15 | <b>event 오버라이딩.</b> 마우스를 떼면 녹색으로 바꾸고 횟수를 1 올린다. |
| 17\~18 | 클릭 횟수를 리턴해 주는 메서드. QPushButton에는 없는, <b>내가 추가한 메서드</b>이다. |

화면은 Designer에서 만들고, 왼쪽 버튼을 `myButton`으로 <b>승격</b>합니다(방법은 30.5절).

🖼️ <b>화면 구성 — ex50_subclass_button / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 110 · windowTitle: <b>MainWindow</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;pushButton | myButton | <b>승격</b> — 기반 클래스: QPushButton, 헤더 파일: myButton · text: <b>myButton</b> |
| │&nbsp;└&nbsp;pushButton_2 | QPushButton | text: <b>PushButton</b> |
| └&nbsp;label | QLabel | text: <b>클릭 횟수 : 0</b> |

📄 <b>[ex50_subclass_button / Main.py](../examples/ex50_subclass_button/Main.py)</b>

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
        self.pushButton.clicked.connect(self.my_click)
        self.pushButton_2.clicked.connect(self.show_count)

    def my_click(self):
        print('myButton clicked')
        self.show_count()

    def show_count(self):
        # getCount() 는 myButton 에 직접 만든 메서드
        self.label.setText('클릭 횟수 : {}'.format(self.pushButton.getCount()))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 11 | 변환된 `gui.py` 안에 `from myButton import myButton`이 들어 있으므로, Main.py에서는 myButton을 따로 import하지 않아도 된다. |
| 18 | myButton도 QPushButton이므로 `clicked` 시그널이 있다. `my_click`에 연결한다. |
| 19 | 일반 PushButton을 누르면 `show_count`가 실행된다. |
| 21\~23 | myButton이 클릭되면 터미널에 출력하고 횟수를 표시한다. |
| 25\~27 | `self.pushButton.getCount()` — myButton에 만든 메서드를 불러 Label에 표시한다. |

## 30.3 실행 결과와 문제점

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex50_subclass_button.png" width="259" alt="처음 (노란색)"><br><sub>처음 (노란색)</sub></td>
<td align="center" valign="bottom"><img src="../images/ex50_subclass_button_p.png" width="259" alt="누르고 있는 동안 (적색)"><br><sub>누르고 있는 동안 (적색)</sub></td>
<td align="center" valign="bottom"><img src="../images/ex50_subclass_button_r.png" width="259" alt="손을 뗀 뒤 (녹색)"><br><sub>손을 뗀 뒤 (녹색)</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
# 누르고 있는 동안  isDown() = False
# 버튼에서 손을 뗀 뒤  getCount() = 1 , label = 클릭 횟수 : 0
# myButton 을 두 번 더 클릭  getCount() = 3 , label = 클릭 횟수 : 0
# 일반 PushButton 클릭
  label = 클릭 횟수 : 3
```

"[예제1-2] 예제1-1에서 버튼의 클릭이 잘되는가? 문제는 무엇인가?" 색은 잘 바뀌지만, 실행해 보면 세 가지가 이상합니다.

- 버튼을 눌러도 <b>눌린 모양이 되지 않는다</b>. 색은 변하나 외형 변화가 없다(`isDown()`이 False).
- `getCount()`는 3인데 <b>`clicked` 시그널이 한 번도 나오지 않는다</b>. 터미널에 `myButton clicked`가 없고 Label도 0 그대로이다.
- 일반 PushButton을 눌러야 비로소 횟수 3이 표시된다.

이유는 28.2절의 그림에 있습니다. 버튼을 눌린 모양으로 그리고 `pressed`·`clicked` 시그널을 방출하는 일은 QPushButton의 `mousePressEvent`와 `mouseReleaseEvent` <b>안에서</b> 일어납니다. 그런데 우리가 같은 이름의 메서드를 만들면서 원래 메서드를 완전히 바꿔치기했으므로, 그 일들이 모두 사라진 것입니다. Qt는 event handler가 Event를 처리했다고 생각하고 더 이상 전파하지 않습니다.

## 30.4 ③ 코드 예제 2 — 기본 event handler 호출

해결 방법은 내 처리를 한 다음 <b>상속받은 Widget의 기본 event handler를 호출</b>하는 것입니다.

📄 <b>[ex51_subclass_fixed / myButton.py](../examples/ex51_subclass_fixed/myButton.py)</b>

```python
from PyQt5.QtWidgets import QPushButton


class myButton(QPushButton):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("background-color: rgb(255, 255, 0);")
        self.clickCount = 0

    def mousePressEvent(self, event):
        self.setStyleSheet("background-color: rgb(255, 0, 0);")
        QPushButton.mousePressEvent(self, event)

    def mouseReleaseEvent(self, event):
        self.setStyleSheet('background-color: rgb(0, 255, 0);')
        self.clickCount = self.clickCount + 1
        QPushButton.mouseReleaseEvent(self, event)

    def getCount(self):
        return self.clickCount
```

| 줄 | 설명 |
|---|---|
| 12 | `QPushButton.mousePressEvent(self, event)` — QPushButton이 원래 하던 일(눌린 모양으로 그리기, `pressed` 방출)을 하게 한다. 받은 `event`를 그대로 넘긴다. |
| 17 | `QPushButton.mouseReleaseEvent(self, event)` — 원래 하던 일(원래 모양으로 그리기, `released`와 `clicked` 방출)을 하게 한다. |

Main.py와 화면은 예제 1과 같습니다(`ex51_subclass_fixed` 폴더).

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex51_subclass_fixed_p.png" width="300" alt="누르고 있는 동안: 적색이면서 눌린 모양"><br><sub>누르고 있는 동안: 적색이면서 눌린 모양</sub></td>
<td align="center" valign="bottom"><img src="../images/ex51_subclass_fixed_r.png" width="300" alt="손을 뗀 뒤: 녹색 · 횟수가 바로 표시된다"><br><sub>손을 뗀 뒤: 녹색 · 횟수가 바로 표시된다</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
# 누르고 있는 동안  isDown() = True
myButton clicked
# 버튼에서 손을 뗀 뒤  getCount() = 1 , label = 클릭 횟수 : 1
myButton clicked
myButton clicked
# myButton 을 두 번 더 클릭  getCount() = 3 , label = 클릭 횟수 : 3
# 일반 PushButton 클릭
  label = 클릭 횟수 : 3
```

이제 누르고 있는 동안 `isDown()`이 True이고, 클릭할 때마다 `myButton clicked`가 출력되며 Label의 횟수도 바로 바뀝니다.

> [!TIP]
> <b>더 알아보기 — super()로 써도 됩니다</b>
>
> `QPushButton.mousePressEvent(self, event)`는 `super().mousePressEvent(event)`로 써도 같은 뜻입니다. `super()`는 "나의 상위 클래스"를 뜻하고, 이때는 `self`를 따로 넘기지 않습니다. `__init__`에서 쓰는 `super().__init__(parent)`와 같은 방식입니다.

> [!TIP]
> <b>더 알아보기 — 기본 handler는 언제 부르나</b>
>
> 기본 동작에 <b>내 동작을 더하고</b> 싶으면 기본 handler를 부르고, 기본 동작을 <b>없애고</b> 싶으면 부르지 않습니다. 28장의 `closeEvent`처럼 handler 안에서 `accept()`/`ignore()`로 직접 결정하는 경우에는 부르지 않아도 됩니다.

## 30.5 Qt Designer에서 Widget 승격하기

Designer의 Widget 상자에는 `myButton`이 없습니다. Push Button을 올려놓으면 변환된 `gui.py`에는 다음처럼 일반 QPushButton을 만드는 코드가 들어갑니다. Designer는 해당 Widget이 subclassing된 객체인지 모르기 때문입니다.

```python
self.pushButton = QtWidgets.QPushButton(self.centralwidget)        # gui.py
```

이 줄을 손으로 아래처럼 고치면 동작은 합니다.

```python
from myButton import myButton
self.pushButton = myButton(self.centralwidget)
```

그러나 GUI를 변경할 때마다 .ui → .py로 변환한 후 subclassing된 Widget을 다시 고쳐 주어야 합니다. 더구나 이 교재의 Main.py는 <b>실행할 때마다 gui.py를 새로 만들기 때문에</b> 손으로 고친 내용이 매번 사라집니다. 그래서 Designer에서는 <b>Widget의 승격</b>을 사용합니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>승격(promote)</b> — Designer에 올려놓은 기본 Widget을 "실제로는 내가 만든 이 class로 만들어 달라"고 표시해 두는 기능. 승격해 두면 변환할 때 import문과 class 이름이 자동으로 바뀝니다.

1. Designer에서 Push Button을 평소처럼 올려놓는다.
2. 그 버튼을 오른쪽 클릭하면 나타나는 <b>"다음으로 승격…"</b> 메뉴를 고른다.
3. '새 승격된 클래스' 칸을 아래 표대로 채운다.
4. <b>추가</b> 버튼을 누른 다음 <b>승격</b> 버튼을 누른다.
5. 객체 탐색기에서 그 버튼의 클래스가 `QPushButton`에서 `myButton`으로 바뀐 것을 확인하고 저장한다.

| 칸 | 넣을 값 | 뜻 |
|---|---|---|
| <b>기반 클래스 이름</b> | QPushButton | 기반이 되는 class. 올려놓은 Widget의 종류가 자동으로 들어간다 |
| <b>승격된 클래스 이름</b> | myButton | 상속받아 새로 만들 class의 이름 |
| <b>헤더 파일</b> | myButton | import될 모듈 이름. Qt는 C++용이었으므로 `mybutton.h`처럼 .h가 표시되지만, PyQt에서는 <b>.py 없이 파일 이름만</b> 기입한다 |

class 이름과 파일 이름이 같을 필요는 없습니다. 파일이 `widgets.py`이고 class가 `myButton`이면 헤더 파일 칸에 `widgets`를 넣습니다. 승격한 뒤 변환된 `gui.py`에는 다음 두 줄이 자동으로 들어갑니다(변환해서 확인).

```python
self.pushButton = myButton(self.centralwidget)
# (중간 생략)
from myButton import myButton
```

한 번 등록한 승격 클래스는 다른 버튼을 오른쪽 클릭했을 때 "다음으로 승격" 아래에 이름이 바로 나타나므로, 두 번째부터는 고르기만 하면 됩니다.

## 30.6 ⑥ 자주 하는 실수

#### ❌ ① 기본 event handler를 부르지 않았다

증상: 색은 바뀌는데 버튼이 눌린 모양이 되지 않고 `clicked`가 나오지 않는다. 오버라이딩한 handler의 끝에 `QPushButton.mousePressEvent(self, event)`처럼 기본 handler 호출을 넣습니다(30.4절).

#### ❌ ② No module named 'mybutton' / 'myButton.h'

승격할 때 헤더 파일 칸의 값이 실제 파일 이름과 다릅니다. Designer가 자동으로 채운 소문자 `mybutton.h`를 그대로 두면 `from mybutton import myButton`이 만들어집니다. 파일이 `myButton.py`이면 헤더 파일 칸을 `myButton`으로 고칩니다. 파일은 Main.py와 같은 폴더에 있어야 합니다.

#### ❌ ③ 'QPushButton' object has no attribute 'getCount'

승격을 하지 않았거나 다른 버튼을 승격했습니다. 객체 탐색기에서 그 버튼의 클래스가 `myButton`인지 확인합니다.

#### ❌ ④ \_\_init\_\_에서 parent를 넘기지 않는다

`def __init__(self):`로 만들면 gui.py의 `myButton(self.centralwidget)`에서 `TypeError: __init__() takes 1 positional argument but 2 were given`이 납니다. `def __init__(self, parent=None):`으로 받고 `super().__init__(parent)`로 넘깁니다. 넘기지 않으면 버튼이 창 안에 놓이지 않습니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - myButton에 `resetCount()` 메서드를 추가하고, 일반 PushButton을 누르면 횟수가 0으로 돌아가게 해 보세요.
> - `QLabel`을 물려받아, 클릭하면 글자가 '클릭됨'으로 바뀌는 `myLabel`을 만들고 승격해 보세요.
> - 오른쪽 일반 PushButton도 같은 방법으로 myButton으로 승격해 보세요. 두 버튼의 횟수는 따로 세어지나요?

> <b>📌 30장 핵심 정리</b>
>
> - subclassing: `class myButton(QPushButton):`처럼 기존 Widget을 물려받아 메서드를 오버라이드하거나 새 메서드를 더한다.
> - event handler를 오버라이딩하면 원래 동작이 사라진다. 원래 동작도 필요하면 `QPushButton.mousePressEvent(self, event)`로 기본 handler를 부른다.
> - Designer에서는 기본 Widget을 올린 뒤 오른쪽 클릭 → "다음으로 승격…"에서 class 이름과 모듈 이름을 적는다.

===================================================== CH 31

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 29장](ch29_event-filter.md) &nbsp;|&nbsp; [31장 →](ch31_qthread.md)
