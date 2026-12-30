[📚 목차](../README.md) &nbsp;|&nbsp; [← 4장](ch04_signal-slot.md) &nbsp;|&nbsp; [6장 →](ch06_qlabel.md)

# 5장 QWidget의 공통 속성과 styleSheet

> <b>🎯 이 장에서 배우는 것</b>
>
> - 속성(property)의 뜻과, 코드에서 속성을 바꾸는 함수 이름의 규칙
> - 모든 Widget에 공통인 속성 7가지
> - styleSheet로 색과 글꼴을 꾸미는 방법

## 5.1 ① 역할과 사용 목적

2장에서 배웠듯이 QWidget은 모든 UI object의 기본입니다. QLabel도 QPushButton도 QWidget을 물려받았으므로, <b>QWidget의 속성은 모든 Widget에서 똑같이 쓸 수 있습니다</b>. 이 장의 내용은 뒤에 나오는 모든 Widget에 그대로 적용됩니다.

<b>속성(Property)</b>이란

- 객체들이 고유하게 유지하는 데이터로 <b>이름(name) : 값(value)</b> 쌍의 형식을 가진다.
- Widget들의 속성을 변경하여 형태, 사용 가능 여부, 크기 등을 변경할 수 있다.
- Designer에는 없고 코드에서 메서드를 통해 변경 가능한 속성도 존재한다.
- 보통 대문자로 시작되는 속성 이름에 `set…`을 붙여서 메서드를 구성한다.<br>예) `object.setVisible(True/False)` : Widget을 보일지 말지 결정

> [!TIP]
> <b>더 알아보기 — 속성 이름과 함수 이름의 규칙</b>
>
> Designer의 속성 편집기에 보이는 이름을 알면 코드의 함수 이름을 짐작할 수 있습니다.
>
> | 하려는 일 | 규칙 | 예 (enabled, text 속성) |
> |---|---|---|
> | <b>값 바꾸기</b> | `set` + 첫 글자를 대문자로 바꾼 속성 이름 | `setEnabled(False)`, `setText('안녕')` |
> | <b>값 읽기</b> | 속성 이름 그대로. True/False 값은 `is`가 붙는 경우가 많다 | `isEnabled()`, `text()` |

## 5.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>enabled</b> | widget의 사용 여부 → 마우스나 키보드 이벤트 허용/불허.<br>부모 widget을 disable하면 child widget도 모두 disable됨 | `setEnabled(True/False)`<br>`isEnabled()` |
| <b>geometry</b> | widget의 x, y, w, h (윈도우 틀 제외, 부모 widget으로부터의 상대 위치) | `setGeometry(x, y, w, h)`<br>`move(x, y)`, `resize(w, h)`<br>`geometry()` |
| <b>minimumSize</b> | widget의 최소 크기 결정 → 설정된 크기 이하로 작아지지 않음 | `setMinimumSize(w, h)` |
| <b>maximumSize</b> | widget의 최대 크기 결정 → 설정된 크기 이상으로 커지지 않음 | `setMaximumSize(w, h)` |
| <b>focusPolicy</b> | widget이 focus를 받는 방법 결정 | `setFocusPolicy(Qt.TabFocus)` 등 |
| <b>statusTip</b> | status bar에 나타나는 툴 팁 | `setStatusTip('설명')` |
| <b>styleSheet</b> | widget의 style 기술 | `setStyleSheet('…')` |
| <b>(visible)</b> | Designer에는 없고 코드에서만 바꾸는 속성의 예. Widget을 보일지 말지 결정 | `setVisible(True/False)`<br>`isVisible()` |

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>enable / disable</b> — 사용할 수 있는 상태 / 사용할 수 없는 상태. disable된 Widget은 흐리게 표시되고 클릭해도 반응하지 않습니다.
> - <b>focus(포커스)</b> — 지금 키보드 입력을 받는 Widget이 누구인지를 나타내는 것. 보통 <kbd>Tab</kbd> 키를 누르면 다음 Widget으로 포커스가 옮겨 갑니다. focusPolicy의 값은 `Qt.TabFocus`(Tab 키로), `Qt.ClickFocus`(클릭으로), `Qt.StrongFocus`(둘 다), `Qt.NoFocus`(받지 않음)입니다.
> - <b>툴 팁(tool tip)</b> — 마우스를 올렸을 때 나오는 짧은 도움말. statusTip은 그 도움말을 창 맨 아래의 상태 바에 보여 줍니다.

## 5.3 ③ 코드 예제

위 속성 표를 직접 확인해 보는 예제입니다. Designer에서는 아래 표대로 Label 하나와 버튼 세 개만 놓고, 속성은 Main.py에서 `set…` 함수로 바꿉니다. (같은 속성을 Designer의 속성 편집기에서 정해도 결과는 같습니다.)

🖼️ <b>화면 구성 — ex09_qwidget_props / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 360 × 220 · windowTitle: <b>QWidget 공통 속성</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| lblBox | QLabel | text: <b>styleSheet로 꾸민 Label</b> · geometry: (20, 20, 200, 40) |
| btnOn | QPushButton | text: <b>enabled = True</b> · geometry: (20, 80, 150, 35) |
| btnOff | QPushButton | text: <b>enabled = False</b> · geometry: (190, 80, 150, 35) |
| btnToggle | QPushButton | text: <b>Label 숨기기 / 보이기</b> · geometry: (20, 130, 320, 35) |

📄 <b>[ex09_qwidget_props / Main.py](../examples/ex09_qwidget_props/Main.py)</b>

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

        self.setMinimumSize(300, 200)      # 이보다 작아지지 않는다
        self.setMaximumSize(500, 300)      # 이보다 커지지 않는다

        # geometry + styleSheet
        self.lblBox.setGeometry(20, 20, 200, 40)
        self.lblBox.setStyleSheet('background-color: navy; color: yellow;')

        # enabled + statusTip
        self.btnOn.setStatusTip('사용할 수 있는 버튼입니다')
        self.btnOff.setEnabled(False)

        # setVisible : Designer 속성 창에는 없고 코드로만 바꾸는 속성
        self.btnToggle.setStatusTip('위쪽 Label을 숨기거나 다시 보여 줍니다')
        self.btnToggle.clicked.connect(self.toggle_label)

        self.statusBar()                   # 상태 바를 만들어 둔다

    def toggle_label(self):
        self.lblBox.setVisible(not self.lblBox.isVisible())
        print('geometry :', self.lblBox.geometry())
        print('visible  :', self.lblBox.isVisible())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 5.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 19\~20 | 창의 처음 크기는 Designer에서 정한 360×220이고, 여기서 최소 300×200, 최대 500×300으로 제한했다. 창의 모서리를 끌어 보면 이 범위 안에서만 크기가 바뀐다. |
| 23\~24 | `setGeometry`로 Label의 위치·크기를(Designer에서 정한 값과 같다. 숫자를 바꿔 보면 Label이 움직인다), `setStyleSheet`로 배경색(남색)과 글자색(노란색)을 정했다. |
| 27 | 보통 버튼. `setStatusTip`으로 상태 바에 나올 설명을 달았다. |
| 28 | `setEnabled(False)`로 사용할 수 없게 만든 버튼. 흐리게 보이고 눌러도 아무 일도 일어나지 않는다. |
| 31\~32 | 이 버튼의 `clicked` 시그널을 `toggle_label` 슬롯에 연결했다(4장). |
| 34 | `self.statusBar()`를 한 번 불러 상태 바를 만들어 둔다. 상태 바가 있어야 statusTip이 보인다. |
| 36\~39 | 슬롯. `isVisible()`로 지금 보이는지 읽고, `not`으로 뒤집어서 `setVisible()`에 넘긴다. 그래서 누를 때마다 보였다 숨었다 한다. 터미널에는 Label의 geometry와 보임 여부를 출력한다. |

## 5.5 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex09_qwidget_props_tip.png" width="360" alt="마우스를 &#x27;enabled = True&#x27; 버튼 위에 올렸을 때"><br><sub>마우스를 &#x27;enabled = True&#x27; 버튼 위에 올렸을 때</sub></td>
<td align="center" valign="bottom"><img src="../images/ex09_qwidget_props_b.png" width="360" alt="아래 버튼을 눌러 Label을 숨겼을 때"><br><sub>아래 버튼을 눌러 Label을 숨겼을 때</sub></td>
</tr>
</table>

<p align="center"><sub>왼쪽: 상태 바에 statusTip이 나타난다. 오른쪽: setVisible(False)가 된 Label은 보이지 않지만 자리는 그대로이다.</sub></p>

아래쪽 버튼을 두 번 누르면 터미널에 다음과 같이 출력됩니다. 숨겨도 geometry 값은 변하지 않는다는 것을 알 수 있습니다.

<b>실행 결과 (터미널 출력)</b>

```text
geometry : PyQt5.QtCore.QRect(20, 20, 200, 40)
visible  : False
geometry : PyQt5.QtCore.QRect(20, 20, 200, 40)
visible  : True
```

> [!TIP]
> <b>더 알아보기 — QRect</b>
>
> `geometry()`가 돌려주는 `QRect(20, 20, 200, 40)`는 사각형(x, y, 너비, 높이)을 나타내는 Qt의 자료형입니다. `.x()`, `.y()`, `.width()`, `.height()`로 값을 하나씩 꺼낼 수 있습니다.

## 5.6 styleSheet의 사용

styleSheet는 <b>Widget의 외형을 꾸미기 위해 지원되는, css와 동일한 코드</b>입니다. css(Cascading Style Sheet)는 원래 웹 페이지를 꾸미기 위한 코드입니다.

#### 쓰는 방법

- Designer에서: widget 오른쪽 클릭 → <b>styleSheet 바꾸기…</b> 또는 속성 창에서 `styleSheet` 선택. 열리는 '스타일시트 편집' 창에 코드를 직접 작성해도 되고, 상단의 메뉴(리소스 추가, 그라데이션 추가, 색 추가, 글꼴 추가)에서 선택하면 코드가 삽입된다.
- 코드에서: `widget.setStyleSheet('코드')`

#### 문법

<b>`속성이름: 값;`</b>의 모양으로 쓰고, 여러 개를 이어서 쓸 수 있습니다. 아래는 스타일시트 편집 창에 적는 예입니다.

```text
background-color: rgb(0, 0, 0);
color: rgb(255, 255, 127);
```

| 자주 쓰는 속성 | 뜻 | 예 |
|---|---|---|
| <b>`color`</b> | 글자색 | `color: yellow;` |
| <b>`background-color`</b> | 배경색 | `background-color: rgb(0, 0, 0);` |
| <b>`font`</b> | 글꼴 (크기와 글꼴 이름) | `font: 16pt "HY궁서B";` |
| <b>`border`</b> | 테두리 (두께, 선 모양, 색) | `border: 1px solid gray;` |
| <b>`image` 등</b> | 그림 넣기 → 6장 6.8절 | `image: url(…);` |

#### 색을 적는 방법

색 정보는 css에 정의된 문자열(색 이름)을 사용할 수 있습니다. `rgb(빨강, 초록, 파랑)`처럼 0\~255 사이의 숫자 세 개로 적거나, `#ff0000`처럼 16진수로 적어도 됩니다.

<table>
<tr><th colspan="6">css에 정의된 색 이름</th></tr>
<tr><td>maroon #800000</td><td>red #ff0000</td><td>orange #ffa500</td><td>yellow #ffff00</td><td>olive #808000</td><td>purple #800080</td></tr>
<tr><td>fuchsia #ff00ff</td><td>white #ffffff</td><td>lime #00ff00</td><td>green #008000</td><td>navy #000080</td><td>blue #0000ff</td></tr>
<tr><td>aqua #00ffff</td><td>teal #008080</td><td>black #000000</td><td>silver #c0c0c0</td><td>gray #808080</td><td></td></tr>
</table>

흑백 인쇄본이라 색 견본은 싣지 않았습니다. 5.3절 예제의 24번째 줄에 색 이름을 하나씩 넣어 화면에서 직접 확인해 보세요.<br>자세한 사항은 https://doc.qt.io/qt-5/stylesheet-reference.html 참조

## 5.7 ⑥ 자주 하는 실수

#### ❌ ① styleSheet가 적용되지 않는다

대부분 문법 실수입니다. 속성 이름과 값 사이에는 <b>콜론(:)</b>, 항목과 항목 사이에는 <b>세미콜론(;)</b>이 있어야 합니다. 철자가 틀린 속성은 오류 메시지 없이 그냥 무시되는 경우가 많으므로 철자를 다시 확인합니다.

```python
label.setStyleSheet('background-color = navy')              # 틀림 ( = 사용 )
label.setStyleSheet('background-color: navy color: yellow')  # 틀림 ( ; 빠짐 )
label.setStyleSheet('background-color: navy; color: yellow;')  # 맞음
```

#### ❌ ② setStyleSheet를 두 번 불렀더니 앞의 것이 사라졌다

`setStyleSheet`는 덧붙이는 것이 아니라 <b>전체를 새로 바꿉니다</b>. 여러 가지를 한꺼번에 적용하려면 한 문자열 안에 모두 적습니다.

#### ❌ ③ statusTip이 보이지 않는다

statusTip은 상태 바에 표시되므로 창이 QMainWindow이고 상태 바가 있어야 합니다. Designer에서 `statusbar`를 지웠거나, 창을 QWidget으로 만들었다면 보이지 않습니다.

#### ❌ ④ 부모를 disable했더니 안의 Widget이 모두 눌리지 않는다

부모를 disable하면 자식도 모두 disable됩니다. 오류가 아니라 정상 동작입니다. 일부만 막고 싶으면 그 Widget에만 `setEnabled(False)`를 씁니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - 24번째 줄의 색을 위 색 이름 표의 다른 색으로 바꿔 보세요.
> - 24번째 줄에 `font: 14pt;`와 `border: 2px solid red;`를 추가해 보세요.
> - `toggle_label` 안에서 `self.btnOff.setEnabled(True)`를 실행하면 어떻게 되나요?

> <b>📌 5장 핵심 정리</b>
>
> - 속성은 이름:값의 쌍이고, 코드에서는 `set속성이름(값)`으로 바꾼다.
> - 공통 속성: enabled, geometry, minimumSize, maximumSize, focusPolicy, statusTip, styleSheet. 모든 Widget에서 쓸 수 있다.
> - styleSheet는 `속성: 값;` 형식의 css 코드이며 `setStyleSheet()`로 적용한다.

===================================================== CH 6

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 4장](ch04_signal-slot.md) &nbsp;|&nbsp; [6장 →](ch06_qlabel.md)
