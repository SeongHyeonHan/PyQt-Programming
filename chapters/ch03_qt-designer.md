[📚 목차](../README.md) &nbsp;|&nbsp; [← 2장](ch02_hello-world.md) &nbsp;|&nbsp; [4장 →](ch04_signal-slot.md)

# 3장 Qt Designer로 화면 만들기

> <b>🎯 이 장에서 배우는 것</b>
>
> - Qt Designer의 화면 구성과 네 가지 편집 모드
> - Designer로 Hello World 화면(.ui 파일)을 만드는 순서
> - .ui 파일을 Python 프로그램에서 쓰는 세 가지 방법과 장단점
> - 다중 상속, `super()`, `setupUi()`의 뜻

## 3.1 Qt Designer란

2장에서는 Label의 위치를 `label.move(50, 20)`처럼 숫자로 정했습니다. Widget이 많아지면 숫자만으로 화면을 짜기가 어렵습니다. <b>Qt Designer</b>는 "Qt 프레임워크가 지원하는 유저 인터페이스 개발 환경"으로, 그림판에서 그림을 그리듯 마우스로 화면을 만들게 해 줍니다.

- Drag and Drop 방식으로 코드를 작성하지 않고 시각적으로 UI를 구성한다.
- IDE가 아니므로 디버깅이나 application의 작성과 같은 기능은 지원하지 않는다.
- 만들고자 하는 UI를 <b>폼(Form)</b>이라 부르고, XML 형식의 <b>.ui 파일</b>로 저장한다.

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>Drag and Drop</b> — 마우스로 끌어다 놓기.
> - <b>IDE(통합 개발 환경)</b> — 코드 편집, 실행, 오류 찾기(디버깅)를 한곳에서 할 수 있는 프로그램. VS Code, PyCharm 등이 있습니다. Designer는 '화면을 그리는 도구'일 뿐 코드를 실행해 주지는 않습니다.
> - <b>디버깅(debugging)</b> — 프로그램의 잘못된 부분(버그)을 찾아 고치는 일.
> - <b>XML</b> — `<이름>내용</이름>`처럼 꺾쇠 표시로 자료의 구조를 적는 글자 파일 형식. 사람이 직접 읽고 쓸 일은 거의 없습니다.

## 3.2 설치와 실행

1. `pip install PyQt5Designer` 명령으로 설치한다.
2. 설치된 Python 폴더의 `Lib/site-packages/QtDesigner` 폴더에 실행 파일(`designer.exe`)이 있다.<br>예) C:\\사용자\\AppData\\Local\\Programs\\Python\\Python311\\Lib\\site-packages\\QtDesigner\\designer.exe
3. 프로그램을 실행한 뒤 <b>파일 메뉴 → 새 폼</b>을 클릭한다.
4. 목록에서 <b>Main Window</b>를 선택하고 <b>생성</b> 버튼을 누른다.

> [!TIP]
> <b>더 알아보기</b>
>
> - `designer.exe`를 매번 찾아가기 번거로우면 마우스 오른쪽 버튼으로 '바로 가기'를 만들어 바탕 화면에 두면 편합니다.
> - Qt Designer는 `pip install PyQt5`만으로는 함께 설치되지 않습니다. 위 명령으로 따로 설치해야 합니다.
> - Designer를 설치할 수 없는 환경이어도 이 교재의 4장 이후 예제는 모두 <b>코드만으로 된 버전</b>을 함께 실었으므로 실습을 계속할 수 있습니다.

## 3.3 화면 구성과 실행 모드

### Tool panel의 구성

<table>
<tr><th>패널</th><th>하는 일</th><th>보통 놓인 위치</th></tr>
<tr><td><b>위젯 상자</b></td><td>UI 구성에 사용할 수 있는 widget들을 모아 놓은 패널</td><td>왼쪽</td></tr>
<tr><td><b>객체 탐색기</b></td><td>폼에 포함된 widget들과 그들의 부모-자식 관계를 보여 줌</td><td>오른쪽 위</td></tr>
<tr><td><b>속성 편집기</b></td><td>선택된 widget의 속성을 편집할 수 있는 패널</td><td>오른쪽 가운데</td></tr>
<tr><td><b>동작 편집기</b></td><td>추가된 동작(Action)을 확인하거나 수정 (추후)</td><td rowspan="3">오른쪽 아래 (탭으로 전환)</td></tr>
<tr><td><b>시그널/슬롯 편집기</b></td><td>추가된 시그널/슬롯을 확인하거나 수정 (추후 → 4장)</td></tr>
<tr><td><b>리소스 탐색기</b></td><td>이미지를 관리하기 위한 리소스 파일 편집 (추후 → 6장)</td></tr>
</table>

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>속성(property)</b> — Widget이 가지고 있는 설정값. 글자(text), 크기(geometry), 사용 가능 여부(enabled) 등이 있습니다. 속성 편집기에서 값을 바꾸면 화면에 바로 반영됩니다.

### 네 가지 실행(편집) 모드

| 모드 | 하는 일 |
|---|---|
| <b>위젯 편집</b> | 자식 widget의 생성 및 속성 초기화, 레이아웃 설정. 평소에 쓰는 기본 모드 |
| <b>시그널/슬롯 편집</b> | 자식 widget 간에 시그널/슬롯 편집 (4장) |
| <b>친구 편집</b> | QLabel의 버디(buddy)를 지정 (6장 6.2절) |
| <b>탭 순서 편집</b> | <kbd>Tab</kbd> 키를 눌렀을 때 widget 사이를 이동하는 순서를 설정 |

보통 위젯 편집 모드에서 폼을 작성한 뒤 나머지 모드의 작업을 수행합니다. 모드는 도구 모음에 나란히 있는 네 개의 아이콘으로 바꿉니다.

### 폼에 Widget을 놓고 미리 보기

위젯 상자에서 Push Button, Radio Button, Check Box, Label, Text Edit 같은 익숙한 widget을 끌어다 Main Window에 놓아 봅니다.

- 배치한 widget을 클릭하고 속성 편집기에서 여러 속성을 살펴보고 바꿔 본다.
- 작성한 폼은 메뉴 바의 <b>폼(O) → 미리 보기(P)…</b> 또는 <kbd>Ctrl</kbd>+<kbd>R</kbd>로 미리 볼 수 있다.
- 대부분의 widget은 코드를 작성하지 않아도 동작한다(버튼이 눌리고, 체크가 되고, 글자가 입력된다). Qt Framework가 지원하기 때문이다.
- 객체 탐색기에는 Main Window에 배치된 widget 정보가 표시된다. `menubar`, `statusbar`는 오른쪽 클릭 후 삭제 메뉴로 지울 수 있고, MainWindow를 오른쪽 클릭해서 다시 추가할 수 있다.
- 폼 안의 widget은 저마다 <b>고유한 이름(objectName)</b>을 가진다. 필요하면 의미 있는 이름으로 바꾼다.

> [!WARNING]
> <b>주의 — objectName은 코드에서 쓰는 변수 이름입니다</b>
>
> 속성 편집기 맨 위의 `objectName`이 바로 Python 코드에서 그 widget을 부르는 이름이 됩니다. 이름이 `label`이면 코드에서 `self.label`로, `btnClear`이면 `self.btnClear`로 씁니다. 한글이나 띄어쓰기는 쓸 수 없고, 대소문자를 구분합니다.

## 3.4 Designer로 만드는 Hello World

"[예제1] Qt Designer를 이용하여 1과 예제 1의 Hello World UI를 구현하라." 2장의 코드 한 줄 한 줄이 Designer의 어떤 작업에 해당하는지 짝지어 봅니다.

| 2장 예제 1의 코드 | Designer에서 하는 일 |
|---|---|
| `w = QWidget()` | QWidget 대신 <b>QMainWindow</b>로 생성 (새 폼 → Main Window) |
| `w.setGeometry(100,100,200,50)` | MainWindow의 `geometry` 속성에서 너비 200, 높이 50으로 변경 |
| `w.setWindowTitle('PyQT')` | QMainWindow의 `windowTitle` 속성을 PyQT로 변경 |
| `label = QLabel(w)` | 위젯 상자에서 Label을 끌어다 놓아 QLabel widget 생성 |
| `label.setText("Hello World")` | QLabel의 `text` 속성 편집 |
| `label.move(50,20)` | 마우스로 끌어서 옮기거나 `geometry`의 X, Y 값을 입력 |

MainWindow가 화면에 처음 나타날 위치(x, y)는 Designer에서 바꿀 수 없습니다. 창의 크기(너비, 높이)만 바꿀 수 있습니다.

#### 따라 하기 — gui.ui 만들기

1. 파일 → 새 폼 → <b>Main Window</b> → 생성.
2. 객체 탐색기에서 `menubar`와 `statusbar`를 각각 오른쪽 클릭 → 삭제 (작은 창이므로 지워 둡니다).
3. 폼의 빈 곳을 클릭해 MainWindow를 선택하고, 속성 편집기에서 `geometry`의 너비를 200, 높이를 50으로, `windowTitle`을 `PyQT`로 바꾼다.
4. 위젯 상자의 <b>Label</b>을 폼 위로 끌어다 놓는다.
5. Label을 더블 클릭하거나 속성 편집기의 `text`에 `Hello World`를 입력한다. 글자가 잘리면 Label의 모서리를 끌어 넓힌다.
6. <kbd>Ctrl</kbd>+<kbd>R</kbd>로 미리 보기를 해서 모양을 확인한다.
7. 파일 → 저장. 이름은 <b>`gui.ui`</b>, 위치는 <b>Python 파일을 둘 실습 폴더</b>로 한다.

> [!TIP]
> <b>더 알아보기 — .ui 파일 속은 이렇게 생겼습니다</b>
>
> 저장된 `gui.ui`를 메모장으로 열면 아래와 같은 XML이 들어 있습니다. Designer가 자동으로 써 주는 것이므로 외울 필요는 없습니다. "어떤 클래스의 widget이, 어떤 이름으로, 어떤 속성값을 가지고, 누구 안에 들어 있는지"가 적혀 있다는 것만 확인합니다. (실제 파일은 줄 나눔이 조금 다를 수 있습니다.)

📄 <b>[gui.ui](../examples/gui.ui)</b>

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>MainWindow</class>
 <widget class="QMainWindow" name="MainWindow">
  <property name="geometry">
   <rect><x>0</x><y>0</y><width>200</width><height>50</height></rect>
  </property>
  <property name="windowTitle">
   <string>PyQT</string>
  </property>
  <widget class="QWidget" name="centralwidget">
   <widget class="QLabel" name="label">
    <property name="geometry">
     <rect><x>50</x><y>15</y><width>100</width><height>20</height></rect>
    </property>
    <property name="text">
     <string>Hello World</string>
    </property>
   </widget>
  </widget>
 </widget>
 <resources/>
 <connections/>
</ui>
```

## 3.5 UI 적용 방법 1 — .ui 파일을 .py 파일로 변환

Designer는 IDE가 아니고 .ui 파일을 만드는 역할만 합니다. app 작성이나 디버깅은 할 수 없습니다. 그리고 Python은 XML 코드를 바로 실행할 수 없으므로, <b>pyuic</b>라는 프로그램으로 .ui를 .py로 바꿔야 합니다.

<b>터미널에 입력</b>

```bash
python -m PyQt5.uic.pyuic -x gui.ui -o gui.py
```

| 명령의 각 부분 | 뜻 |
|---|---|
| <b>`python -m PyQt5.uic.pyuic`</b> | PyQt5에 들어 있는 변환 프로그램 pyuic를 실행한다. |
| <b>`-x`</b> | 변환된 파일만 단독으로 실행해 볼 수 있도록 시험 실행용 코드를 끝에 덧붙인다. |
| <b>`gui.ui`</b> | 변환할 디자이너 파일 |
| <b>`-o gui.py`</b> | 변환 결과를 저장할 파일 이름 (o는 output) |

같은 일을 하는 짧은 명령 `pyuic5 -x gui.ui -o gui.py`도 PyQt5와 함께 설치됩니다. 명령은 `gui.ui`가 있는 폴더에서 실행해야 합니다.

#### 변환된 gui.py의 내부

```python
class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(200, 50)
        ...
    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "PyQT"))
        self.label.setText(_translate("MainWindow", "Hello World"))
```

- `Ui_` 뒤에 사용자가 만든 window object 이름을 붙여서 클래스가 만들어진다. 폼의 objectName이 `MainWindow`이므로 클래스 이름은 `Ui_MainWindow`이다.
- `setupUi`가 실제 UI를 구성하는 메서드이다. Designer에서 마우스로 한 작업이 이 안에 Python 코드로 바뀌어 들어 있다.
- 생성된 .py 파일을 실행하면(`python gui.py`) Designer에서 작성한 UI 화면이 실행된다.

#### 예제 2 — 변환한 .py를 import해서 사용

실제 프로그램은 UI와 (동작을 담당하는) 코드를 함께 가집니다. 그런데 UI가 바뀌어 .ui를 다시 .py로 변환하면 <b>기존 .py에 직접 써 넣었던 코드는 사라집니다</b>. 그래서 생성된 `gui.py`는 건드리지 않고, 다른 파일에서 <b>import해서 UI로만</b> 사용합니다.

📄 <b>[ex03_ui_to_py.py](../examples/ex03_ui_to_py.py)</b>

```python
import sys
from PyQt5.QtWidgets import *
from gui import Ui_MainWindow


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 3 | 변환된 `gui.py` 파일에서 `Ui_MainWindow` 클래스를 import한다. `gui`는 파일 이름에서 `.py`를 뺀 것이다. |
| 6 | `class Form(QMainWindow, Ui_MainWindow):` — QMainWindow와 Ui_MainWindow로부터 <b>다중 상속</b>한다. 괄호 안에 부모 클래스를 두 개 적었다. Form은 '창의 기능'(QMainWindow)과 '화면을 구성하는 방법'(Ui_MainWindow)을 모두 물려받는다. |
| 7\~8 | `super().__init__()` — 부모 클래스의 `__init__`을 호출한다. 창으로서의 준비 작업이 여기서 이루어진다. |
| 9 | `self.setupUi(self)` — setupUi 메서드로 UI를 구성한다. 괄호 안의 `self`는 "이 창(나 자신) 위에 화면을 구성하라"는 뜻이다. 이 줄이 실행되고 나면 `self.label`처럼 objectName으로 widget을 쓸 수 있다. |
| 14 | `w = Form()` — 사용자가 작성한 UI 클래스를 생성한다. |

> [!NOTE]
> <b>설명 — super()</b>
>
> - `super()`는 자식 클래스에서 부모 클래스의 메서드나 속성에 접근할 수 있도록 해 주는 내장 함수이다.
> - 부모 클래스의 메서드 호출 → `super().메서드()` / 자신의 메서드 호출 → `self.메서드()`
> - 부모의 `__init__`를 호출하려면 → `super().__init__()`
> - `super()`를 사용하면 부모 객체를 알 필요가 없다 → 수정 및 복잡한 상속에 유리하다.

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>다중 상속</b> — 부모 클래스를 둘 이상 두는 것. 아버지에게서 '창'의 능력을, 어머니에게서 '화면 구성' 능력을 함께 물려받는다고 생각하면 됩니다.

<p align="center">
<img src="../images/ex03_ui_to_py.png" width="200" alt="실행 결과: Designer에서 그린 화면이 그대로 나타난다. 이 장의 예제 2·3·4는 실행 화면이 모두 같다.">
<br><sub>실행 결과: Designer에서 그린 화면이 그대로 나타난다. 이 장의 예제 2·3·4는 실행 화면이 모두 같다.</sub>
</p>

## 3.6 UI 적용 방법 2 — .ui 파일을 직접 사용

"[예제3] .ui 파일을 그대로 사용하는 다음 코드를 분석하라." UI가 바뀔 때마다 .ui 파일을 .py로 변환하는 것은 불편합니다. `uic.loadUiType()` 메서드를 쓰면 프로그램이 실행될 때 .ui 파일을 바로 읽어 들입니다.

📄 <b>[ex04_loaduitype.py](../examples/ex04_loaduitype.py)</b>

```python
import sys
from PyQt5.QtWidgets import *
from PyQt5 import uic

form_class, base_class = uic.loadUiType('gui.ui')


class Form(base_class, form_class):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 3 | `from PyQt5 import uic` — .ui 파일을 다루는 uic 모듈을 가져온다. |
| 5 | `uic.loadUiType('gui.ui')`는 <b>form_class</b>와 Qt <b>base_class</b>를 튜플(값 두 개의 묶음)로 돌려준다. form_class는 방법 1의 `Ui_MainWindow`에 해당하고, base_class는 폼의 종류인 `QMainWindow`이다. 왼쪽에 변수 두 개를 쉼표로 적어서 하나씩 나누어 받았다. |
| 8 | base_class와 form_class로부터 다중 상속한다. 결국 방법 1의 `class Form(QMainWindow, Ui_MainWindow)`와 같은 뜻이다. |
| 11 | setupUi 메서드로 UI를 구성한다. 방법 1과 똑같다. |

이 방법은 편집기의 <b>Auto Complete 기능을 사용할 수 없습니다</b>. 편집기는 프로그램을 실행하기 전에는 .ui 파일 안에 어떤 widget이 있는지 알 수 없기 때문입니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>Auto Complete(자동 완성)</b> — `self.label.`까지 입력하면 편집기가 쓸 수 있는 함수 목록(`setText`, `clear` …)을 보여 주는 기능.

#### ❌ 자주 하는 실수 — .ui 파일을 찾지 못한다

<b>터미널 출력</b>

```text
FileNotFoundError: [Errno 2] No such file or directory: 'gui.ui'
```

`'gui.ui'`처럼 파일 이름만 쓰면 Python은 <i>현재 작업 폴더</i>에서 파일을 찾습니다. 편집기에 따라 작업 폴더가 .py 파일이 있는 폴더와 다를 수 있어서 이 오류가 자주 납니다.

<b>해결 1:</b> 터미널에서 `cd` 명령으로 실습 폴더에 들어간 다음 실행합니다.<br> <b>해결 2</b><b>:</b> ".py 파일이 있는 폴더"를 기준으로 경로를 만들어 줍니다. 4장부터의 예제는 이 방법을 씁니다.

```python
import os
UI_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gui.ui')
form_class, base_class = uic.loadUiType(UI_PATH)
```

## 3.7 UI 적용 방법 3 — 변환을 Python 코드에서 실행

"[예제4] .py 변환을 python 코드에서 실행하는 다음 코드를 분석하라." 방법 1의 변환 명령을 사람이 직접 입력하는 대신, 프로그램이 시작할 때 외부 명령으로 실행하게 한 뒤 변환된 .py를 import합니다.

📄 <b>[ex05_os_system.py](../examples/ex05_os_system.py)</b>

```python
import os
import sys
from PyQt5.QtWidgets import *

GUI_FILE_NAME = 'gui'
os.system('python -m PyQt5.uic.pyuic -x ' + GUI_FILE_NAME + '.ui -o ' + GUI_FILE_NAME + '.py')
from gui import Ui_MainWindow


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 1 | `import os` — 운영체제의 기능을 쓰게 해 주는 모듈. |
| 5\~6 | `os.system('명령')`은 Python에서 외부 command를 실행한다. 문자열을 `+`로 이어 붙여서 3.5절의 변환 명령(`python -m PyQt5.uic.pyuic -x gui.ui -o gui.py`)을 만든 것이다. gui 변경이 없을 때는 이 두 줄을 주석 처리해도 된다. |
| 7 | 방금 만들어진 `gui.py`에서 UI 클래스를 import한다. 변환이 끝난 <b>뒤에</b> import해야 하므로 이 줄은 반드시 6번째 줄 아래에 있어야 한다. |
| 10\~ | 나머지는 방법 1(예제 2)과 완전히 같다. |

이 방법은 변환이 자동으로 되면서도, 실제 .py 파일이 만들어지므로 에디터에서 코딩할 때 <b>Auto Complete 기능을 사용할 수 있습니다</b>. `self.label.`을 입력하면 `text`, `movie`, `setAlignment` 같은 목록이 나옵니다. Qt가 익숙하지 않을 때는 이 자동 완성(auto complete) 기능을 활용하면 코드 작성이 편리합니다.

> [!WARNING]
> <b>주의</b>
>
> - 6번째 줄의 명령은 `python`이라는 이름으로 Python을 실행합니다. 여러분의 컴퓨터에서 `py`나 `python3`로 실행한다면 문자열의 맨 앞 단어를 그에 맞게 바꿉니다.
> - 방법 2와 마찬가지로 `gui.ui`가 있는 폴더에서 실행해야 합니다.

### 수업에서 쓰는 형식 — Main.py + gui.ui

수업 코드는 방법 3을 조금 다듬은 아래 형식으로 되어 있습니다. `os.system` 대신 `subprocess.run`을 쓰는 것만 다르고 하는 일은 같습니다. <b>이 교재의 4.5절부터 모든 예제가 이 형식</b>이므로 여기서 한 번 자세히 봐 둡니다.

📄 <b>[ex05b_main_template / Main.py](../examples/ex05b_main_template/Main.py)</b>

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


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 1 | `subprocess` — 다른 프로그램(명령)을 실행하게 해 주는 Python 기본 모듈. |
| 4 | Designer로 만든 파일의 이름(확장자 제외). `gui.ui`를 쓰므로 `'gui'`이다. |
| 5\~10 | `subprocess.run([…])`은 리스트에 적힌 명령을 실행하고 끝날 때까지 기다린다. 리스트의 내용을 이어 붙이면 3.5절의 변환 명령 `python -m PyQt5.uic.pyuic -x gui.ui -o gui.py`가 된다. `sys.executable`은 지금 이 프로그램을 실행하고 있는 Python의 경로이므로, 컴퓨터에 따라 명령 이름이 `python`, `py`, `python3`로 달라도 고칠 필요가 없다. `f'{GUI_FILE_NAME}.ui'`는 문자열 안에 변수의 값을 끼워 넣는 f-문자열로, `'gui.ui'`가 된다. |
| 11 | 방금 만들어진 `gui.py`에서 UI 클래스 `Ui_MainWindow`를 import한다. 변환이 끝난 뒤에 import해야 하므로 반드시 10번째 줄 아래에 둔다. |
| 14 | `QMainWindow`(창)와 `Ui_MainWindow`(Designer로 만든 화면)를 함께 물려받는 클래스 `Form`을 만든다. |
| 15\~17 | `setupUi(self)`가 실행되면 Designer에서 만든 Widget들이 만들어지고, objectName이 `label`인 Widget은 `self.label`로 쓸 수 있게 된다. <b>우리가 쓰는 코드는 항상 이 줄 아래에 온다.</b> |
| 20\~24 | 2장에서 배운 실행 부분. 언제나 똑같다. |

> <b>📌 이 교재의 예제 읽는 법 (4.5절부터)</b>
>
> - 예제 하나가 <b>폴더 하나</b>입니다. 폴더 안에 `gui.ui`(Designer로 만든 화면)와 `Main.py`(동작을 적은 코드)가 들어 있습니다.
> - 교재에는 <b>Main.py만</b> 싣습니다. 화면(`gui.ui`)은 코드 대신 <b>화면 구성표</b>(점선 상자)로 보여 줍니다. 표에 적힌 objectName·종류·값대로 Designer에서 직접 만들어도 되고, 예제 파일에 들어 있는 `gui.ui`를 그대로 써도 됩니다.
> - Main.py의 1\~17번째 줄과 마지막 다섯 줄은 모든 예제에서 같습니다. <b>예제마다 달라지는 부분은 18번째 줄부터</b>입니다.
> - 실행: `Main.py`가 있는 폴더에서 `python Main.py`. 실행하면 같은 폴더에 `gui.py`가 자동으로 만들어집니다.

> [!WARNING]
> <b>주의</b>
>
> - `gui.py`는 실행할 때마다 새로 만들어집니다. <b>gui.py를 직접 고치면 다음 실행 때 사라집니다.</b> 화면은 Designer에서, 동작은 Main.py에서 고칩니다.
> - Designer에서 화면을 고쳤으면 <b>저장(<kbd>Ctrl</kbd>+<kbd>S</kbd>)한 뒤</b> 실행해야 반영됩니다.
> - 다른 폴더에서 실행하면 `gui.ui`를 찾지 못해 변환이 실패합니다. 그러면 `from gui import …`에서 `ModuleNotFoundError`가 나거나, 예전에 만들어 둔 `gui.py`가 대신 쓰여 고친 화면이 반영되지 않습니다. 에디터의 작업 폴더가 `Main.py`가 있는 폴더인지 확인합니다.

## 3.8 세 가지 방법 비교

| 방법 | UI가 바뀌면 | Auto Complete | 이럴 때 좋다 |
|---|---|---|---|
| <b>1. pyuic로 변환 후 import</b> | 변환 명령을 다시 입력해야 한다 | 사용 가능 | UI가 거의 확정되었을 때 |
| <b>2. `loadUiType()`으로 직접 사용</b> | 아무것도 안 해도 된다. 실행하면 반영된다 | 사용 불가 | 화면을 자주 고치며 연습할 때 |
| <b>3. `os.system()`으로 자동 변환</b> | 실행할 때마다 자동으로 변환된다 | 사용 가능 | 두 장점을 모두 원할 때 |

세 방법 모두 마지막 모양은 같습니다. <b>"창 클래스 + UI 클래스를 다중 상속 → `super().__init__()` → `self.setupUi(self)`"</b> 이 세 줄이 Designer로 만든 화면을 쓰는 공식입니다.

> <b>📌 3장 핵심 정리</b>
>
> - Qt Designer는 화면(폼)을 마우스로 그려서 .ui 파일(XML)로 저장하는 도구이다. 코드를 실행하거나 디버깅하지는 못한다.
> - widget의 objectName이 코드에서 `self.이름`으로 쓰이는 변수 이름이 된다.
> - .ui를 쓰는 방법: ① pyuic로 .py 변환 ② `uic.loadUiType()` ③ `os.system()`으로 자동 변환.
> - 변환된 .py 파일은 직접 고치지 않는다. 다시 변환하면 고친 내용이 사라진다.

===================================================== CH 4

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 2장](ch02_hello-world.md) &nbsp;|&nbsp; [4장 →](ch04_signal-slot.md)
