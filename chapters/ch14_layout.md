[📚 목차](../README.md) &nbsp;|&nbsp; [← 13장](ch13_container.md) &nbsp;|&nbsp; [15장 →](ch15_calculator.md)

# 14장 Layout — Widget을 자동으로 배치하기

> <b>🎯 이 장에서 배우는 것</b>
>
> - 좌표를 직접 정하는 방식의 문제점과 Layout Manager의 역할
> - Designer의 Layout 도구 8가지와 그에 해당하는 코드
> - sizePolicy — Layout 안에서 Widget의 크기가 정해지는 원리
> - Splitter와 Spacer의 쓰임새

## 14.1 Layout Manager란

<b>Layouts: GUI 프로그래밍에서 widget을 배치하기 위한 방법이나 도구</b>

13장까지의 예제는 `setGeometry(20, 20, 75, 23)`처럼 위치와 크기를 숫자로 정했습니다. 이 방식을 정리하면 다음과 같습니다.

- GUI widget들은 픽셀 단위의 절대 좌표를 지정하여 윈도우/컨테이너에 배치한다.
- 좌표는 geometry 속성에 의해 정의된 윈도우/컨테이너 차원에 대해 상대적이다.
- <b>절대 좌표로 위치를 지정하는 방식의 문제점</b>
  - 윈도우의 크기가 변경되어도 widget의 크기는 그대로 유지
  - 해상도가 다른 디스플레이에서는 모양이 일관되지 않을 수 있음
  - 구성된 GUI의 재디자인의 어려움 → widget의 크기 맞추기, alignment 등

예를 들어 버튼을 (20, 20)에 놓으면 창을 아무리 키워도 버튼은 왼쪽 위 구석에 작게 남아 있습니다. 버튼 하나를 중간에 끼워 넣으려면 그 뒤의 모든 Widget 좌표를 다시 계산해야 합니다.

<b>Layout Manager</b>: QT는 widget의 위치 지정 및 배치를 편리하게 하기 위한 layout manager set을 제공합니다. Layout은 "이 Widget들을 가로로 나란히 놓아 줘"처럼 <i>규칙</i>만 정해 두면, 창 크기에 맞춰 각 Widget의 위치와 크기를 대신 계산해 주는 관리자입니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>절대 좌표</b> — (x, y)를 숫자로 딱 정해 주는 위치.
> - <b>해상도</b> — 화면을 이루는 pixel의 수. 같은 100 pixel이라도 해상도가 높은 화면에서는 더 작게 보입니다.
> - <b>Layout(레이아웃)</b> — 배치 방식. 화면에 보이는 부품이 아니라 Widget들을 정렬해 주는 보이지 않는 틀입니다.

## 14.2 Qt Designer에서 Layouts 사용

Layout의 사용: <b>Layout toolbar</b>, 또는 마우스 오른 클릭 → <b>배치 메뉴</b>

| 도구 | 하는 일 | 코드에서 쓰는 클래스 |
|---|---|---|
| <b>수평으로 배치</b> | 선택된 widget들을 수평 방향으로 나란히 배치 | `QHBoxLayout` |
| <b>수직으로 배치</b> | 선택된 widget들을 수직 방향으로 나란히 배치 | `QVBoxLayout` |
| <b>splitter 사용 수평 배치</b> | 선택된 widget을 splitter를 사용해 수평으로 배치 | `QSplitter(Qt.Horizontal)` |
| <b>splitter 사용 수직 배치</b> | 선택된 widget을 splitter를 사용해 수직으로 배치 | `QSplitter(Qt.Vertical)` |
| <b>격자형 배치</b> | 선택된 widget을 격자 형태로 배치 | `QGridLayout` |
| <b>Form Layout</b> | 선택된 widget을 두 개의 열을 가지는 형태로 배치 | `QFormLayout` |
| <b>Layout 해제</b> | 지정된 layouts를 해제 | — |
| <b>크기 조정</b> | 포함된 widget의 크기에 맞게 layouts를 자동 조정 | `adjustSize()` |

- 포함하고자 하는 widget들을 선택한 후 메뉴를 선택한다 → toolbar도 가능하다.
- QLayout 클래스도 가능 → 좌측 위젯 상자 <b>Layouts</b>에 포함된 widget: Vertical Layout, Horizontal Layout, Grid Layout, Form Layout. (빈 Layout을 먼저 놓고 그 안으로 Widget을 끌어다 넣는 방법)

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>splitter(스플리터)</b> — Widget 사이의 경계선을 사용자가 마우스로 끌어 크기를 나눠 가질 수 있게 해 주는 장치. 실행 시 동적으로 크기 조절이 됩니다.
> - <b>격자(grid)</b> — 바둑판처럼 행(가로줄)과 열(세로줄)로 나뉜 칸.

### 참고 — 코드에서 Layout을 쓰는 방법

이 교재의 예제는 Layout을 모두 Designer에서 만들므로 아래 코드를 직접 쓸 일은 없습니다. Designer로 만든 Layout도 변환된 `gui.py`를 열어 보면 아래와 같은 코드로 바뀌어 있으므로, 읽을 수 있을 정도로만 알아 둡니다.

```python
btn1 = QPushButton('확인')          # ① widget 을 만든다 (부모와 좌표를 주지 않는다)
btn2 = QPushButton('취소')
lay = QHBoxLayout(self)            # ② layout 을 만든다. 괄호 안은 이 layout 이 관리할 widget
lay.addWidget(btn1)                # ③ layout 에 widget 을 차례로 넣는다
lay.addWidget(btn2)
```

| 함수 | 내용 |
|---|---|
| <b>`QHBoxLayout(widget)`<br>`widget.setLayout(layout)`</b> | 그 widget(창, Group Box 등)의 안쪽을 이 layout이 관리하게 한다. 둘 중 하나만 쓰면 된다. |
| <b>`addWidget(widget)`</b> | layout에 widget을 넣는다. 넣는 순서대로 왼쪽→오른쪽(수평) 또는 위→아래(수직)로 놓인다. |
| <b>`addLayout(layout)`</b> | layout 안에 다른 layout을 넣는다. |
| <b>`addWidget(widget, 행, 열)`<br>`addWidget(widget, 행, 열, 행수, 열수)`</b> | QGridLayout 전용. 행·열 번호는 0부터. 뒤의 두 숫자는 몇 칸을 차지할지(병합)를 뜻한다. |
| <b>`addRow('이름표', widget)`</b> | QFormLayout 전용. 왼쪽에 Label, 오른쪽에 입력 widget이 놓인 한 줄을 추가한다. |
| <b>`addStretch()`</b> | 늘어나는 빈 공간(Spacer)을 넣는다. (14.7절) |

<b>Layout에 넣은 Widget에는 `move()`나 `setGeometry()`를 쓰지 않습니다</b>. 위치와 크기는 Layout이 정합니다.

## 14.3 예제 1 — 여러 Layouts 만들어 보기

"[예제 1] 여러 Layouts를 만들어 보고 Layouts에 대해 이해하라."

- Layout에 포함된 widget은 layout 내에서 이동 가능
- 이미 만들어진 layout에 widget이나 다른 layout도 추가 가능
- 폼 배치: Form Layout 추가 후 더블 클릭하여 (줄을) 추가

#### Designer에서 따라 하기

1. Label 4개를 폼에 놓고, 구분이 되도록 styleSheet로 배경색을 서로 다르게 준다.
2. Label 4개를 모두 선택하고(<kbd>Ctrl</kbd>+클릭 또는 마우스로 둘러싸기) Layout toolbar의 <b>수평으로 배치</b>를 누른다. 빨간 테두리가 생기면 Layout이 만들어진 것이다.
3. 같은 방법으로 Label 묶음을 더 만들어 <b>수직으로 배치</b>, <b>격자형 배치</b>, <b>splitter 사용 수평/수직 배치</b>를 각각 해 본다.
4. 위젯 상자의 <b>Form Layout</b>을 폼에 놓고 더블 클릭하여 '이름', '나이' 같은 줄을 추가한다.
5. Layout 안의 Label을 끌어서 순서를 바꿔 보고, 다른 Label을 Layout 안으로 끌어다 넣어 본다.

#### 완성된 화면과 Main.py

네 가지 Layout을 Group Box에 하나씩 넣고, 그 Group Box들을 다시 Layout으로 배치했습니다. (Splitter는 14.5절에서 다룹니다.) 폼 배치에 쓰인 한 줄 입력 칸(QLineEdit)과 콤보 박스(QComboBox)는 16장과 17장에서 배웁니다.

> [!TIP]
> <b>더 알아보기 — Layout이 든 화면 구성표 읽는 법</b>
>
> - <i>기울임꼴</i>로 적힌 줄이 Layout(또는 Spacer)이고, 그 아래에 한 칸 들여 쓴 줄들이 그 Layout 안에 든 것입니다. 위에서 아래로 적힌 순서가 곧 왼쪽→오른쪽(수평), 위→아래(수직) 순서입니다.
> - Layout 안에 든 Widget에는 geometry가 적혀 있지 않습니다. 위치와 크기를 Layout이 정하기 때문입니다.
> - 격자 Layout과 폼 Layout 안의 줄에는 <b>"0행 1열"</b>처럼 칸의 위치가 적혀 있습니다. 폼 Layout에서 0열은 이름표, 1열은 입력 Widget입니다.
> - Group Box 바로 아래에 Layout이 적혀 있으면, Group Box를 선택하고 Layout 도구를 눌러 <b>Group Box 안쪽 전체</b>에 Layout을 지정했다는 뜻입니다. 맨 위의 Layout은 Main Window(폼의 빈 곳)를 선택하고 지정한 것입니다.
> - Layout의 objectName(`verticalLayout`, `horizontalLayout_2`…)은 Designer가 자동으로 붙인 이름 그대로입니다. 똑같이 맞출 필요는 없습니다.

🖼️ <b>화면 구성 — ex27_layouts / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 520 × 330 · windowTitle: <b>Layouts 활용</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;groupBox | QGroupBox | title: <b>수평 배치</b> |
| │&nbsp;└&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;│&nbsp;└&nbsp;label | QLabel | text: <b>Label1</b> · styleSheet: `background-color: white; border: 1px solid gray;` |
| │&nbsp;│&nbsp;└&nbsp;label_2 | QLabel | text: <b>Label2</b> · styleSheet: `background-color: lightgray; border: 1px solid gray;` |
| │&nbsp;│&nbsp;└&nbsp;label_3 | QLabel | text: <b>Label3</b> · styleSheet: `background-color: silver; border: 1px solid gray;` |
| │&nbsp;│&nbsp;└&nbsp;label_4 | QLabel | text: <b>Label4</b> · styleSheet: `background-color: darkgray; border: 1px solid gray;` |
| └&nbsp;horizontalLayout_2 | 수평 Layout |   |
| │&nbsp;└&nbsp;groupBox_2 | QGroupBox | title: <b>수직 배치</b> |
| │&nbsp;│&nbsp;└&nbsp;verticalLayout_2 | 수직 Layout |   |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_5 | QLabel | text: <b>Label1</b> · styleSheet: `background-color: white; border: 1px solid gray;` |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_6 | QLabel | text: <b>Label2</b> · styleSheet: `background-color: lightgray; border: 1px solid gray;` |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_7 | QLabel | text: <b>Label3</b> · styleSheet: `background-color: silver; border: 1px solid gray;` |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_8 | QLabel | text: <b>Label4</b> · styleSheet: `background-color: darkgray; border: 1px solid gray;` |
| │&nbsp;└&nbsp;groupBox_3 | QGroupBox | title: <b>격자형 배치</b> |
| │&nbsp;│&nbsp;└&nbsp;gridLayout | 격자 Layout |   |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_9 | QLabel | 0행 0열 · text: <b>Label1</b> · styleSheet: `background-color: white; border: 1px solid gray;` |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_10 | QLabel | 0행 1열 · text: <b>Label2</b> · styleSheet: `background-color: lightgray; border: 1px solid gray;` |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_11 | QLabel | 0행 2열 · text: <b>Label3</b> · styleSheet: `background-color: silver; border: 1px solid gray;` |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_12 | QLabel | 1행 1열 · text: <b>Label4</b> · styleSheet: `background-color: darkgray; border: 1px solid gray;` |
| │&nbsp;└&nbsp;groupBox_4 | QGroupBox | title: <b>폼 배치</b> |
| │&nbsp;│&nbsp;└&nbsp;formLayout | 폼 Layout |   |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_13 | QLabel | 0행 0열 · text: <b>이름:</b> |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;lineEdit | QLineEdit | 0행 1열 |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_14 | QLabel | 1행 0열 · text: <b>나이:</b> |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;lineEdit_2 | QLineEdit | 1행 1열 |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;label_15 | QLabel | 2행 0열 · text: <b>성별:</b> |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;cmbGender | QComboBox | 2행 1열 |

📄 <b>[ex27_layouts / Main.py](../examples/ex27_layouts/Main.py)</b>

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

        # 폼 배치 안의 콤보 박스에 항목을 넣는다
        self.cmbGender.addItems(['남자', '여자'])


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 화면 | 구분이 되도록 Label의 styleSheet로 배경색을 서로 다르게 주었다(구성표의 styleSheet 값). 흑백으로 인쇄해도 구분되도록 회색 계열의 색을 썼다. |
| 20 | 배치는 모두 Designer에서 끝났으므로 Main.py가 할 일은 콤보 박스에 항목을 넣는 한 줄뿐이다(17장). |

<p align="center">
<img src="../images/ex27_layouts.png" width="520" alt="창의 모서리를 끌어 크기를 바꾸면 모든 Label과 입력 칸이 함께 늘어나고 줄어든다. 코드에 좌표가 하나도 없다는 점에 주목한다.">
<br><sub>창의 모서리를 끌어 크기를 바꾸면 모든 Label과 입력 칸이 함께 늘어나고 줄어든다. 코드에 좌표가 하나도 없다는 점에 주목한다.</sub>
</p>

## 14.4 sizePolicy — 크기 조정 정책

sizePolicy는 <b>Layout Manager에서 widget의 크기 조정 방식을 결정하는 정책</b>입니다. Layout은 Widget의 크기를 마음대로 정하는 것이 아니라, 각 Widget이 가진 다음 정보를 보고 정합니다.

| 결정 요소 | 내용 |
|---|---|
| <b>minimumSize, maximumSize</b> | minimumSize: Widget의 크기 변화가 가능한 최소 크기<br>maximumSize: Widget의 크기 변화가 가능한 최대 크기<br>minimumSize와 maximumSize가 동일할 경우 크기 변화 불가 (5장) |
| <b>`sizeHint()` 메서드</b> | Widget이 이상적으로 사용하기를 권장하는 크기를 반환하는 메서드<br>Widget의 크기를 결정할 때 참고하는 기본적인 크기 정보<br>반드시 해당 크기로 표시되는 것은 아님 → sizePolicy 등 상황에 따라 실제 크기 변경 가능 |
| <b>`minimumSizeHint()`</b> | Widget이 사용성을 유지하기 위해 권장하는 최소 크기를 반환하는 메서드<br>minimumSize가 설정되어 있지 않은 경우 Widget의 최소 크기를 판단하는 데 참고 |

Layout Manager는 widget의 resize 시 전략을 위해 다양한 sizePolicy를 제공합니다.

| policy | 늘림 | 줄임 | 확장 | 무시 | 내용 |
|---|---|---|---|---|---|
| <b>Fixed</b> | X | X | X | X | sizeHint() 크기로 고정 |
| <b>Minimum</b> | O | X | X | X | sizeHint()보다 작아질 수 없으며, 확대 가능 |
| <b>Maximum</b> | X | O | X | X | sizeHint()보다 커질 수 없으며, 축소 가능 |
| <b>Preferred</b> | O | O | X | X | sizeHint()를 권장하며, 축소·확대 가능 |
| <b>Expanding</b> | O | O | O | X | 축소·확대 가능, 남는 공간 적극 활용 |
| <b>MinimumExpanding</b> | O | X | O | X | Minimum + 남는 공간 적극 활용 |
| <b>Ignored</b> | O | O | X | O | sizeHint()를 무시, 가능한 공간을 최대한 사용 |

> [!TIP]
> <b>더 알아보기 — 표 읽는 법</b>
>
> - <b>늘림 / 줄임</b>: sizeHint보다 커질 수 있는가 / 작아질 수 있는가.
> - <b>확장</b>: 남는 공간이 있을 때 <i>적극적으로</i> 가져가려 하는가. 한 줄에 Preferred인 Widget과 Expanding인 Widget이 함께 있으면, 남는 공간은 Expanding 쪽이 가져갑니다.
> - sizePolicy는 <b>가로와 세로를 따로</b> 정합니다. 코드에서는 `setSizePolicy(가로 정책, 세로 정책)`이고 값은 `QSizePolicy.Fixed`, `QSizePolicy.Expanding`처럼 씁니다. Designer에서는 속성 편집기의 sizePolicy 아래 '수평 정책', '수직 정책'입니다.
> - Widget 종류마다 기본값이 다릅니다. PyQt 5.15에서 확인한 값은 다음과 같습니다.
>
> | Widget | 가로 | 세로 | 그래서 Layout 안에서 |
> |---|---|---|---|
> | <b>QPushButton, QCheckBox</b> | Minimum | Fixed | 가로로는 늘어나지만 높이는 그대로다 |
> | <b>QLabel</b> | Preferred | Preferred | 가로·세로 모두 늘어나고 줄어든다 |
> | <b>QLineEdit</b> | Expanding | Fixed | 가로 공간을 적극적으로 차지한다 |
> | <b>QTextEdit</b> | Expanding | Expanding | 남는 공간을 모두 차지한다 |

#### 코드 예제

🖼️ <b>화면 구성 — ex28_sizepolicy / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 420 × 150 · windowTitle: <b>sizePolicy 연습</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;btnFixed | QPushButton | text: <b>Fixed</b> |
| │&nbsp;└&nbsp;btnMinimum | QPushButton | text: <b>Minimum</b> |
| │&nbsp;└&nbsp;btnExpanding | QPushButton | text: <b>Expanding</b> |
| └&nbsp;btnTall | QPushButton | text: <b>세로 Expanding</b> |

📄 <b>[ex28_sizepolicy / Main.py](../examples/ex28_sizepolicy/Main.py)</b>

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

        # 윗줄 : 가로 sizePolicy 가 서로 다른 버튼 3개
        self.btnFixed.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.btnMinimum.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        self.btnExpanding.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        # 아랫줄 : 세로 sizePolicy 를 Expanding 으로 바꾼 버튼
        self.btnTall.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        print('sizeHint        :', self.btnFixed.sizeHint())
        print('minimumSizeHint :', self.btnFixed.minimumSizeHint())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 20\~22 | 버튼 세 개의 <b>가로</b> 정책을 Fixed, Minimum, Expanding으로 다르게 주었다. 세로는 모두 Fixed. |
| 25 | 아래 버튼은 세로 정책을 Expanding으로 바꾸었다. 창의 높이가 커지면 이 버튼이 세로로 늘어난다. |
| 27\~28 | 버튼이 권장하는 크기(sizeHint)와 최소 크기(minimumSizeHint)를 출력한다. 글자 길이와 글꼴에 따라 달라지는 값이다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex28_sizepolicy.png" width="318" alt="처음 크기 (420×150)"><br><sub>처음 크기 (420×150)</sub></td>
<td align="center" valign="bottom"><img src="../images/ex28_sizepolicy_b.png" width="485" alt="창을 키운 뒤 (640×220)"><br><sub>창을 키운 뒤 (640×220)</sub></td>
</tr>
</table>

<p align="center"><sub>Fixed와 Minimum 버튼은 그대로이고, 늘어난 가로 공간은 Expanding 버튼이 모두 가져갔다. 늘어난 세로 공간은 아래 버튼이 차지했다.</sub></p>

<b>실행 결과 (터미널 출력)</b>

```text
sizeHint        : PyQt5.QtCore.QSize(80, 28)
minimumSizeHint : PyQt5.QtCore.QSize(80, 28)
```

Minimum 버튼은 '늘어날 수 있지만' 옆에 Expanding 버튼이 있어 양보했습니다. Expanding 버튼이 없었다면 Minimum 버튼이 늘어났을 것입니다.

## 14.5 예제 2 — MainWindow layout과 Splitter

"[예제2] Splitter를 사용하여 다음 예제와 같은 Layout을 만들어 보자." 왼쪽에는 버튼 두 개(push 1, push 2)가 Vertical Layout으로(Splitter 없음), 오른쪽에는 Label1과 Label2가 좌우로, 그 아래 Label3이 놓이며 Label 사이의 경계가 Splitter입니다.

- 윈도우 크기 변경 시 내부 위젯도 같이 변경 → <b>Window도 Layout을 가지고 있음</b>
- Main Window에 배치된 widget도 Layout이 가능함 — Main Window 선택 후 toolbar의 layout 선택 → Window 내의 모든 widget에 적용
- PushButton은 형태가 제대로 나오는가? — 수직 sizePolicy가 default Fixed → 필요에 따라 sizePolicy 변경

#### Designer에서 따라 하기

1. Label1과 Label2를 선택하고 <b>splitter 사용 수평 배치</b>.
2. 방금 만든 splitter와 Label3을 함께 선택하고 <b>splitter 사용 수직 배치</b>.
3. 버튼 두 개를 선택하고 <b>수직으로 배치</b>.
4. 폼의 빈 곳을 클릭해 Main Window를 선택하고 <b>수평으로 배치</b>. 창 전체에 Layout이 적용되어, 미리 보기에서 창 크기를 바꾸면 안의 Widget이 함께 변한다.
5. 버튼이 세로로 늘어나지 않으면 두 버튼의 sizePolicy '수직 정책'을 Expanding으로 바꾼다.

🖼️ <b>화면 구성 — ex29_splitter / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 420 × 260 · windowTitle: <b>MainWindow layout과 sizePolicy</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| horizontalLayout | 수평 Layout |   |
| └&nbsp;verticalLayout | 수직 Layout |   |
| │&nbsp;└&nbsp;btnPush1 | QPushButton | text: <b>push 1</b> |
| │&nbsp;└&nbsp;btnPush2 | QPushButton | text: <b>push 2</b> |
| └&nbsp;splitRight | QSplitter | orientation: Vertical |
| │&nbsp;└&nbsp;splitTop | QSplitter | orientation: Horizontal |
| │&nbsp;│&nbsp;└&nbsp;label | QLabel | text: <b>Label1</b> · styleSheet: `background-color: white;` |
| │&nbsp;│&nbsp;└&nbsp;label_2 | QLabel | text: <b>Label2</b> · styleSheet: `background-color: lightgray;` |
| │&nbsp;└&nbsp;label_3 | QLabel | text: <b>Label3</b> · styleSheet: `background-color: darkgray;` |

📄 <b>[ex29_splitter / Main.py](../examples/ex29_splitter/Main.py)</b>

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

        # 버튼의 세로 sizePolicy 는 기본이 Fixed 이므로 Expanding 으로 바꾼다
        self.btnPush1.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Expanding)
        self.btnPush2.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Expanding)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 20\~21 | 버튼의 세로 정책이 기본값 Fixed이면 버튼은 얇은 채로 남고 위아래에 빈 공간이 생긴다. Expanding으로 바꿔 세로로도 늘어나게 한다. |
| 화면 | 구성표에서 `splitRight`(세로 Splitter) 안에 `splitTop`(가로 Splitter)과 Label3이 들어 있고, `splitTop` 안에 Label1과 Label2가 들어 있다. Splitter는 Layout과 달리 그 자체가 Widget이라 기울임꼴이 아니다. 맨 위의 수평 Layout은 Main Window에 지정한 것으로, 왼쪽에 버튼의 수직 Layout, 오른쪽에 Splitter가 놓인다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex29_splitter.png" width="343" alt="처음 크기"><br><sub>처음 크기</sub></td>
<td align="center" valign="bottom"><img src="../images/ex29_splitter_b.png" width="457" alt="창을 키운 뒤"><br><sub>창을 키운 뒤</sub></td>
</tr>
</table>

<p align="center"><sub>창을 키우면 버튼과 Label이 모두 함께 커진다. Label1과 Label2 사이, 위아래 Label 사이의 경계에 마우스를 대고 끌면 크기가 나뉜다.</sub></p>

## 14.6 예제 3 — QSpacerItem

"[예제3] 다음 예제를 통해 Spacer의 특징에 대해 이해하라." Spacer는 <b>Layout에 빈 공간이 필요할 시 배치하는 widget</b>입니다.

- Horizontal Spacer: 수평 방향 빈 공간 필요 시 사용
- Vertical Spacer: 수직 방향 빈 공간 필요 시 사용

이 예제의 화면은 위에 넓은 입력 영역, 아래에 '저장' 버튼이 있는 창입니다. 그냥 Layout에 넣으면 창의 크기에 따라 버튼의 크기가 변합니다. 버튼의 <b>양쪽에</b> Spacer를 넣으면 항상 창의 가운데에, <b>왼쪽에만</b> 넣으면 항상 창의 오른쪽 끝에 배치됩니다. Spacer는 용수철처럼 남는 공간을 밀어내며 채웁니다.

Designer에서는 위젯 상자의 Spacers 묶음에서 Horizontal Spacer를 끌어 버튼 옆에 놓고, Spacer와 버튼을 함께 선택해 '수평으로 배치'합니다. Spacer는 Designer에서 파란 용수철 모양으로 보이지만 실행하면 보이지 않습니다.

한 창에서 세 경우를 비교합니다. Spacer는 Designer에서 놓기만 하면 되므로 Main.py는 3.7절의 기본 틀 그대로이고 더 쓸 코드가 없습니다(예제 폴더 `ex30_spacer`).

🖼️ <b>화면 구성 — ex30_spacer / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 360 × 250 · windowTitle: <b>Spacer 연습</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;txtEdit | QTextEdit |   |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;pushButton | QPushButton | text: <b>저장 (Spacer 없음)</b> |
| └&nbsp;horizontalLayout_2 | 수평 Layout |   |
| │&nbsp;└&nbsp;horizontalSpacer | Spacer | Horizontal |
| │&nbsp;└&nbsp;pushButton_2 | QPushButton | text: <b>저장 (가운데)</b> |
| │&nbsp;└&nbsp;horizontalSpacer_2 | Spacer | Horizontal |
| └&nbsp;horizontalLayout_3 | 수평 Layout |   |
| │&nbsp;└&nbsp;horizontalSpacer_3 | Spacer | Horizontal |
| │&nbsp;└&nbsp;pushButton_3 | QPushButton | text: <b>저장 (오른쪽)</b> |

| 구성표 | 설명 |
|---|---|
| txtEdit | 여러 줄을 입력할 수 있는 QTextEdit(위젯 상자의 Text Edit). 여기서는 넓은 영역을 차지하는 용도로만 썼다. |
| 첫째 줄 | Spacer 없이 버튼만 넣었다. 버튼의 가로 정책이 Minimum(늘어날 수 있음)이므로 창 너비만큼 늘어난다. |
| 둘째 줄 | Spacer → 버튼 → Spacer. 양쪽의 빈 공간이 똑같이 늘어나 버튼이 가운데에 온다. |
| 셋째 줄 | 왼쪽에만 Spacer를 넣어 버튼을 오른쪽 끝으로 민다. 대화 상자의 '확인' 버튼 배치에 흔히 쓰는 방법이다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex30_spacer.png" width="325" alt="처음 크기"><br><sub>처음 크기</sub></td>
<td align="center" valign="bottom"><img src="../images/ex30_spacer_b.png" width="470" alt="창을 가로로 키운 뒤"><br><sub>창을 가로로 키운 뒤</sub></td>
</tr>
</table>

<p align="center"><sub>첫 번째 버튼은 창 너비를 따라 늘어나고, 두 번째와 세 번째 버튼은 크기가 그대로인 채 가운데와 오른쪽 끝을 유지한다.</sub></p>

> [!TIP]
> <b>더 알아보기</b>
>
> Designer로 Spacer를 넣은 .ui를 변환하면 `QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)`과 `addItem(…)`이라는 코드가 만들어집니다. Spacer도 결국 "가로 정책이 Expanding인 빈 칸"이라는 뜻입니다. 직접 코드를 쓸 때는 Layout의 `addStretch()`가 같은 일을 합니다.

## 14.7 자주 하는 실수

#### ❌ ① Layout을 만들었는데 창 크기를 바꿔도 Widget이 따라 변하지 않는다

Designer에서 Widget들끼리만 Layout으로 묶고 <b>폼(Main Window) 자체에는 Layout을 지정하지 않은</b> 경우로, 창 크기를 바꿔도 안의 내용이 따라 변하지 않습니다. 객체 탐색기의 centralwidget 아이콘에 빨간 금지 표시가 있으면 Layout이 없는 것입니다.

#### ❌ ② (코드로 Layout을 만들 때) 한 Widget에 Layout을 두 번 지정했다

<b>터미널 출력</b>

```text
QLayout: Attempting to add QLayout "" to Form "", which already has a layout
```

한 Widget은 최상위 Layout을 하나만 가질 수 있습니다. 여러 Layout을 쓰려면 하나만 Widget에 지정하고 나머지는 그 안에 `addLayout`으로 넣습니다.

#### ❌ ③ Layout 안의 Widget에 move()나 setGeometry()를 썼다

오류는 나지 않지만 Layout이 위치와 크기를 다시 계산하므로 효과가 없습니다. 크기를 바꾸고 싶으면 sizePolicy, `setMinimumSize()`, `setMaximumSize()`, `setFixedSize()`를 씁니다.

#### ❌ ④ (코드로 Layout을 만들 때) QMainWindow에 Layout을 직접 지정했다

QMainWindow는 메뉴 바·Central widget·상태 바를 배치하는 자기만의 Layout을 이미 가지고 있습니다(2.5절). `QVBoxLayout(self)`가 아니라 `QVBoxLayout(central)`처럼 <b>Central widget에</b> 지정합니다.

#### ❌ ⑤ 버튼이 세로로 늘어나지 않는다

버튼의 수직 sizePolicy 기본값이 Fixed이기 때문입니다. 수직 정책을 Expanding으로 바꿉니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - `ex27`의 격자형 배치에서 Label4의 양옆을 Designer에서 끌어 1행 전체(3열)를 차지하게 해 보세요. 화면 구성표의 표기로는 "1행 0열 (3열 병합)"입니다.
> - `ex30`에 '버튼을 항상 왼쪽 끝에' 두는 네 번째 줄을 추가해 보세요.
> - 12장 `ex25_radio_container`의 화면을 Designer에서 좌표 없이 Layout만으로 다시 만들어 보세요. Main.py는 고칠 필요가 없습니다.

> <b>📌 14장 핵심 정리</b>
>
> - 절대 좌표는 창 크기·해상도가 바뀌면 모양이 깨지고 고치기 어렵다. Layout은 규칙에 따라 자동으로 배치한다.
> - 수평(QHBoxLayout), 수직(QVBoxLayout), 격자(QGridLayout), 폼(QFormLayout), 그리고 사용자가 경계를 끌 수 있는 Splitter(QSplitter).
> - Layout 안에서의 크기는 sizeHint와 sizePolicy로 정해진다. 버튼의 세로 정책은 기본이 Fixed이다.
> - Spacer(`addStretch()`)는 늘어나는 빈 공간으로, Widget을 가운데나 한쪽 끝으로 민다.
> - 창 자체에도 Layout을 지정해야 창 크기를 따라 내용이 변한다. QMainWindow는 Central widget에 지정한다.

===================================================== CH 15

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 13장](ch13_container.md) &nbsp;|&nbsp; [15장 →](ch15_calculator.md)
