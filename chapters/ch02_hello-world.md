[📚 목차](../README.md) &nbsp;|&nbsp; [← 1장](ch01_gui-and-pyqt.md) &nbsp;|&nbsp; [3장 →](ch03_qt-designer.md)

# 2장 첫 프로그램 Hello World

> <b>🎯 이 장에서 배우는 것</b>
>
> - PyQt 프로그램이 공통으로 갖는 기본 구조 세 단계
> - QApplication, QWidget, QMainWindow의 역할
> - 부모-자식 관계와 화면 좌표(geometry)
> - 이벤트 루프와 `app.exec_()`

## 2.1 예제 1 — 창에 Hello World 표시하기

첫 예제입니다. "PyQt로 작성된 GUI 프로그램의 기본 구조를 분석하라." 아래 코드를 `ex01_hello.py`라는 이름으로 저장합니다.

📄 <b>[ex01_hello.py](../examples/ex01_hello.py)</b>

```python
import sys
from PyQt5.QtWidgets import *

if __name__ == '__main__':

    app = QApplication(sys.argv)

    w = QWidget()
    w.setGeometry(100, 100, 200, 50)
    w.setWindowTitle('PyQT')

    label = QLabel(w)
    label.setText("Hello World")
    label.move(50, 20)
    w.show()

    sys.exit(app.exec_())
```

#### 실행 방법

터미널에서 파일을 저장한 폴더로 이동한 다음 아래와 같이 입력합니다. (편집기의 '실행' 버튼을 눌러도 됩니다.)

<b>터미널에 입력</b>

```bash
python ex01_hello.py
```

<p align="center">
<img src="../images/ex01_hello.png" width="200" alt="실행 결과: 제목이 &#x27;PyQT&#x27;인 작은 창 안에 Hello World가 표시된다. 창의 × 버튼을 누르면 프로그램이 끝난다.">
<br><sub>실행 결과: 제목이 'PyQT'인 작은 창 안에 Hello World가 표시된다. 창의 × 버튼을 누르면 프로그램이 끝난다.</sub>
</p>

## 2.2 프로그램의 기본 구조 세 단계

이 코드는 세 덩어리로 나눌 수 있습니다. 앞으로 만드는 모든 PyQt 프로그램이 이 순서를 따릅니다.

<p align="center">
<img src="../images/fig01.png" width="634" alt="그림">
</p>

### 1. import — 부품 상자 가져오기 (1\~2번째 줄)

| 줄 | 설명 |
|---|---|
| 1 | `import sys` — Python에 기본으로 들어 있는 `sys` 모듈을 가져옵니다. 프로그램을 실행할 때 넘겨받은 값(`sys.argv`)과 프로그램을 끝내는 함수(`sys.exit`)를 쓰기 위해서입니다. |
| 2 | `from PyQt5.QtWidgets import *` — QtWidgets 모듈 안의 모든 클래스(`QApplication`, `QWidget`, `QLabel` 등)를 가져옵니다. `*`는 '전부'라는 뜻입니다. |
| 4 | `if __name__ == '__main__':` — "이 파일을 직접 실행했을 때만 아래 코드를 실행하라"는 Python의 관용 표현입니다. 지금은 '프로그램의 시작점'이라고 이해하면 됩니다. 밑줄(`_`)이 앞뒤로 <b>두 개씩</b>입니다. |

### 2. QApplication 객체 생성 (6번째 줄)

`app = QApplication(sys.argv)`는 프로그램 전체를 관리하는 <b>관리자</b>를 한 명 만드는 줄입니다. 화면에는 아무것도 나타나지 않지만, 이 줄이 없으면 어떤 Widget도 만들 수 없습니다. `sys.argv`는 터미널에서 프로그램을 실행할 때 뒤에 붙인 옵션들의 목록으로, 그대로 넘겨주기만 하면 됩니다.

### 3. User Interface 구성 (8\~15번째 줄)

| 줄 | 설명 |
|---|---|
| 8 | `w = QWidget()` — 빈 Widget을 하나 만듭니다. 괄호 안이 비어 있으므로 <b>부모가 없는</b> Widget이고, 부모가 없는 Widget은 독립된 <b>창(window)</b>이 됩니다. |
| 9 | `w.setGeometry(100, 100, 200, 50)` — 창의 위치와 크기를 정합니다. 순서는 <b>(x, y, 너비, 높이)</b>이고 단위는 pixel입니다. 모니터 왼쪽 위에서 오른쪽으로 100, 아래로 100만큼 떨어진 곳에 너비 200, 높이 50인 창을 둡니다. |
| 10 | `w.setWindowTitle('PyQT')` — 창 맨 위 제목 표시줄에 나올 글자를 정합니다. |
| 12 | `label = QLabel(w)` — 글자를 보여 주는 Label을 만듭니다. 괄호 안에 `w`를 넣었으므로 <b>w가 부모</b>가 되고, Label은 w 창 <i>안에</i> 그려집니다. |
| 13 | `label.setText("Hello World")` — Label에 표시할 글자를 정합니다. |
| 14 | `label.move(50, 20)` — Label을 부모(w) 안에서 x=50, y=20 위치로 옮깁니다. 이때 기준점 (0, 0)은 모니터가 아니라 <b>부모 창의 왼쪽 위</b>입니다. |
| 15 | `w.show()` — 창을 화면에 보여 줍니다. Widget은 만들기만 해서는 보이지 않고, `show()`를 불러야 나타납니다. 부모를 보여 주면 그 안의 자식(Label)도 함께 보입니다. |

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>Widget(위젯)</b> — 화면을 이루는 부품 하나하나. 창, 글자(Label), 버튼이 모두 Widget입니다.
> - <b>pixel(픽셀)</b> — 화면을 이루는 가장 작은 점. 화면에서의 길이 단위로 씁니다.
> - <b>부모(parent) / 자식(child)</b> — Widget을 다른 Widget 안에 넣으면, 담는 쪽이 부모이고 담기는 쪽이 자식입니다. 자식은 부모 안에만 그려지고, 부모가 닫히면 함께 사라집니다.
> - <b>인자(argument)</b> — 함수를 부를 때 괄호 안에 넣어 주는 값.

#### 좌표는 어떻게 세나요?

<p align="center">
<img src="../images/fig02.png" width="661" alt="그림">
</p>

화면 좌표는 수학 시간의 좌표와 달리 <b>아래로 갈수록 y가 커집니다</b>. 정리하면 다음과 같습니다.

- geometry 속성은 출력 위치를 결정하며 (x, y, 너비, 높이)로 구성되고 단위는 pixel이다.
- 창(MainWindow)은 화면의 왼쪽 위를, child widget은 부모의 왼쪽 위를 (0, 0)으로 인식한다.

### 4. 이벤트 루프 진입 (17번째 줄)

`sys.exit(app.exec_())`는 두 가지 일을 합니다.

- `app.exec_()` — "app을 통해 exec\_ 메서드를 호출하면 이벤트 루프에 진입"합니다. 프로그램은 이 줄에서 멈춰 서서, 사용자가 마우스를 움직이거나 키보드를 누를 때마다 알맞은 Widget에 알려 주는 일을 끝없이 반복합니다. "exit()를 호출하거나 main widget이 소멸하면 루프가 끝"납니다. 즉 창을 닫으면 이 줄이 끝납니다.
- `sys.exit(...)` — "sys.exit() 메서드는 안전한 종료를 보장"합니다. 이벤트 루프가 끝나면서 돌려준 종료 코드를 운영체제에 전달하고 프로그램을 끝냅니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>이벤트(event)</b> — 마우스 클릭, 키 입력, 창 크기 변경처럼 프로그램에 일어나는 '사건'.
> - <b>이벤트 루프(event loop)</b> — 이벤트가 생기기를 기다렸다가 처리하고, 다시 기다리는 일을 반복하는 것. 식당 직원이 손님의 주문을 기다렸다가 처리하고 다시 기다리는 것과 같습니다. 이 루프가 돌고 있어야 창이 화면에 떠 있고 클릭에 반응합니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - 9번째 줄의 숫자를 `(300, 200, 400, 100)`으로 바꾸면 창이 어디에 얼마나 크게 나타나나요?
> - 14번째 줄을 `label.move(0, 0)`으로 바꾸면 글자가 어디로 가나요?
> - 15번째 줄 `w.show()`를 지우고 실행하면 어떻게 되나요? (창이 보이지 않는데 프로그램은 끝나지 않습니다. 터미널에서 <kbd>Ctrl</kbd>+<kbd>C</kbd>로 끝냅니다.)

## 2.3 QApplication 클래스

#### ① 역할과 사용 목적

<b>GUI app의 제어 흐름과 설정을 관리</b>하는 클래스입니다. 화면에 보이는 부품은 아니지만 모든 PyQt 프로그램에 꼭 하나 있어야 합니다. 하는 일은 다음과 같습니다.

| 하는 일 | 쉬운 설명 |
|---|---|
| <b>시스템 설정</b> | 사용자의 desktop 설정(예: 제어판의 글꼴·색 설정)을 반영해서 app을 초기화한다. |
| <b>이벤트 핸들링</b> | 윈도우 시스템에서 이벤트를 받아서 관련된 widget으로 전달한다. (2.2절의 이벤트 루프) |
| <b>Command line 인자 분석</b> | 실행할 때 넘겨받은 인자(`sys.argv`)를 분석해서 그에 따라 내부 상태를 설정한다. |
| <b>Application window 정보</b> | 배치된 widget의 상태나 여러 윈도우의 상태를 파악한다. |

#### ② 꼭 기억할 규칙 두 가지

- 많은 초기화를 수행하므로 <b>UI 관련 다른 object가 생성되기 전에</b> 생성되어야 한다.
- QtWidgets 라이브러리를 사용할 때는 window 수에 관계없이 <b>반드시 하나의</b> QApplication 객체가 존재해야 한다.

#### ③ 주요 함수

| 함수 | 설명 |
|---|---|
| <b>`QApplication(sys.argv)`</b> | 관리자 객체를 만든다. |
| <b>`app.exec_()`</b> | 이벤트 루프를 시작한다. 창이 모두 닫히면 끝난다. |

#### ❌ 자주 하는 실수 — QApplication보다 Widget을 먼저 만들었다

아래와 같은 메시지가 나오면서 프로그램이 바로 꺼집니다. (실제 실행해서 확인한 메시지입니다.)

<b>터미널 출력</b>

```text
QWidget: Must construct a QApplication before a QWidget
```

<b>해결:</b> `app = QApplication(sys.argv)` 줄이 어떤 Widget을 만드는 줄보다도 위에 있어야 합니다.

## 2.4 QWidget 클래스

#### ① 역할과 사용 목적

<b>모든 UI object의 기본</b>이 되는 클래스입니다. Label, 버튼 같은 모든 Widget은 QWidget을 물려받아(상속) 만들어졌습니다. 그래서 QWidget이 가진 기능(크기 바꾸기, 보이기/숨기기 등)은 모든 Widget에서 똑같이 쓸 수 있습니다. QWidget에는 많은 멤버 함수가 있지만, QWidget 자체로 쓰기보다는 주로 하위 클래스에서 사용합니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>상속(inheritance)</b> — 이미 있는 클래스의 기능을 그대로 물려받아 새 클래스를 만드는 것. 물려주는 쪽을 <i>부모 클래스(상위 클래스)</i>, 물려받는 쪽을 <i>자식 클래스(하위 클래스)</i>라고 합니다. 2.2절의 '부모 Widget'(화면에서 담는 쪽)과는 다른 이야기이니 헷갈리지 않도록 합니다.

#### ② Widget의 세 가지 쓰임새

| 구분 | 설명 | 예제 1에서 |
|---|---|---|
| <b>Top-level widget</b> | 부모가 없는 widget으로, 항상 독립적인 window로 존재 | `w = QWidget()` |
| <b>Child widget</b> | Non-window widget으로서 부모 widget 안에 표시. 대부분의 widget은 child widget으로 사용됨 | `label = QLabel(w)` |
| <b>Composite widget</b> | 몇 개의 child widget들을 그룹으로 포함하는 widget | Label을 담고 있는 `w` |

#### ③ 주요 함수

| 함수 | 설명 |
|---|---|
| <b>`setGeometry(x, y, w, h)`</b> | 위치와 크기를 한 번에 정한다. |
| <b>`move(x, y)`</b> | 위치만 바꾼다. |
| <b>`resize(w, h)`</b> | 크기만 바꾼다. (4·6장 예제) |
| <b>`setWindowTitle('글자')`</b> | 창의 제목을 정한다. Top-level widget에서만 의미가 있다. |
| <b>`show()`</b> | Widget을 화면에 보여 준다. |

QWidget이 가진 공통 속성(enabled, styleSheet 등)은 5장에서 자세히 다룹니다.

## 2.5 QMainWindow 클래스

#### ① 역할과 사용 목적

<b>Application의 main window를 생성하는 클래스</b>입니다. 우리가 흔히 쓰는 프로그램의 창에는 맨 위에 메뉴가 있고, 그 아래 도구 모음이 있고, 맨 아래 상태 표시줄이 있습니다. QMainWindow는 이런 틀(framework)을 미리 갖춘 창입니다. 3장부터의 예제는 대부분 QMainWindow를 사용합니다.

#### ② QMainWindow의 layout

<p align="center">
<img src="../images/fig03.png" width="391" alt="그림">
</p>

| 영역 | 쉬운 설명 |
|---|---|
| <b>Menu Bar</b> | '파일', '편집' 같은 메뉴가 놓이는 맨 윗줄 |
| <b>Tool Bar</b> | 자주 쓰는 기능을 아이콘 버튼으로 모아 둔 도구 모음. 위·아래·왼쪽·오른쪽에 둘 수 있다. |
| <b>Dock widget</b> | 창 가장자리에 붙였다 떼었다 할 수 있는 보조 패널 |
| <b>Central widget</b> | 창의 가운데, 실제 내용이 들어가는 곳. Label·버튼 같은 Widget은 여기에 올린다. |
| <b>Status Bar</b> | 맨 아랫줄. 현재 상태나 도움말을 짧게 보여 준다. |

#### ③ 코드 예제

구조를 눈으로 확인할 수 있는 짧은 예제를 만들어 봅니다. 이 예제부터는 창을 <b>클래스로 만드는 방식</b>을 씁니다. 3장 이후의 예제가 모두 이 모양이므로 여기서 미리 익혀 둡니다.

📄 <b>[ex02_mainwindow.py](../examples/ex02_mainwindow.py)</b>

```python
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QLabel


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('QMainWindow 연습')
        self.setGeometry(100, 100, 320, 160)

        # 1) 가운데 영역(Central widget)에 놓을 빈 판을 만든다
        central = QWidget()
        self.setCentralWidget(central)

        # 2) Central widget 위에 Label을 올린다 (부모 = central)
        label = QLabel('여기가 Central widget 영역입니다', central)
        label.move(40, 40)

        # 3) 메뉴 바와 상태 바는 QMainWindow가 이미 가지고 있다
        self.menuBar().addMenu('파일')
        self.statusBar().showMessage('여기가 Status Bar 영역입니다')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = MyWindow()
    w.show()
    sys.exit(app.exec_())
```

#### ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 2 | 필요한 클래스의 이름을 하나씩 적어서 가져왔습니다. `import *`와 결과는 같지만, 어떤 클래스가 어느 모듈에서 오는지 눈에 보여서 공부할 때 도움이 됩니다. 3장부터의 예제는 코드를 짧게 하려고 `import *`를 씁니다. |
| 5 | `class MyWindow(QMainWindow):` — QMainWindow를 물려받아 '나만의 창' 설계도를 만듭니다. |
| 6\~7 | `__init__`은 객체가 만들어질 때 자동으로 실행되는 함수입니다. `super().__init__()`은 부모 클래스(QMainWindow)의 준비 작업을 먼저 실행하라는 뜻으로, <b>반드시 맨 먼저</b> 써야 합니다. (3장 3.5절에서 다시 설명합니다.) |
| 8\~9 | `self`는 '지금 만들어지고 있는 이 창 자신'입니다. `self.setWindowTitle(...)`은 예제 1의 `w.setWindowTitle(...)`과 같은 일을 합니다. |
| 12\~13 | 빈 QWidget을 만들어 `setCentralWidget()`으로 가운데 영역에 끼웁니다. QMainWindow에는 Central widget이 하나 있어야 그 위에 다른 Widget을 올릴 수 있습니다. |
| 16\~17 | Label을 만들 때 글자와 부모를 한 번에 넘겼습니다. `QLabel('글자', 부모)`는 `QLabel(부모)` 다음에 `setText('글자')`를 부르는 것과 같습니다. 부모가 `central`이므로 좌표 (40, 40)은 Central widget의 왼쪽 위가 기준입니다. |
| 20\~21 | `menuBar()`와 `statusBar()`는 QMainWindow가 가진 메뉴 바와 상태 바를 돌려줍니다. 메뉴 하나를 추가하고 상태 바에 글자를 표시했습니다. |
| 24\~28 | 예제 1과 같은 세 단계입니다. `w = MyWindow()`가 실행되는 순간 6\~21번째 줄이 실행되어 화면이 구성됩니다. |

#### ⑤ 실행 결과

<p align="center">
<img src="../images/ex02_mainwindow.png" width="320" alt="맨 위에 메뉴 바(&#x27;파일&#x27;), 가운데에 Central widget, 맨 아래에 상태 바가 보인다.">
<br><sub>맨 위에 메뉴 바('파일'), 가운데에 Central widget, 맨 아래에 상태 바가 보인다.</sub>
</p>

#### ⑥ 자주 하는 실수

#### ❌ QMainWindow에 Widget을 올렸는데 메뉴 바와 겹쳐 보인다

`QLabel('글자', self)`처럼 부모를 창 자신(`self`)으로 주면 좌표의 기준이 창 전체의 왼쪽 위가 되어서 메뉴 바 위에 겹칠 수 있습니다. <b>해결:</b> Central widget을 만들고 그것을 부모로 줍니다(12\~16번째 줄).

#### ❌ `super().__init__()`을 빠뜨렸다

<b>터미널 출력</b>

```text
RuntimeError: super-class __init__() of type MyWindow was never called
```

<b>해결:</b> `__init__` 안의 첫 줄에 `super().__init__()`을 씁니다.

## 2.6 PyQt5와 PyQt6 — exec\_()와 exec()

이벤트 루프를 시작하는 함수의 이름이 버전에 따라 다르다는 뜻입니다.

| 버전 | 이벤트 루프 시작 | 설명 |
|---|---|---|
| <b>PyQt5</b> | `sys.exit(app.exec_())` | 이 교재의 방식. PyQt 5.15에서는 `app.exec()`도 동작하는 것을 확인했습니다. |
| <b>PyQt6</b> | `sys.exit(app.exec())` | 밑줄이 붙은 `exec_()`는 없어졌습니다. `exec()`만 쓸 수 있습니다. |

밑줄이 붙은 이름은 예전 Python 2에서 `exec`가 예약어(이름으로 쓸 수 없는 단어)였기 때문에 생긴 것입니다. PyQt6로 넘어갈 때는 `import`의 `PyQt5`를 `PyQt6`로, `exec_()`를 `exec()`로 바꾸는 것부터 시작합니다. 그 밖의 차이는 29.5절에 정리했습니다.

> <b>📌 2장 핵심 정리</b>
>
> - PyQt 프로그램의 뼈대: ① QApplication 생성 → ② UI 구성 후 `show()` → ③ `app.exec_()`로 이벤트 루프 진입.
> - QApplication은 반드시 하나, 그리고 다른 Widget보다 먼저 만든다.
> - 부모가 없는 Widget은 창이 되고, 부모가 있는 Widget은 부모 안에 그려진다.
> - geometry는 (x, y, 너비, 높이). 창은 화면, 자식은 부모의 왼쪽 위가 (0, 0)이다.
> - QMainWindow는 메뉴 바·툴 바·Central widget·상태 바를 갖춘 창이다.

===================================================== CH 3

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 1장](ch01_gui-and-pyqt.md) &nbsp;|&nbsp; [3장 →](ch03_qt-designer.md)
