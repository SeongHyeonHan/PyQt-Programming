[📚 목차](../README.md) &nbsp;|&nbsp; [← 12장](ch12_qradiobutton.md) &nbsp;|&nbsp; [14장 →](ch14_layout.md)

# 13장 Container — 다른 Widget을 담는 Widget

> <b>🎯 이 장에서 배우는 것</b>
>
> - 컨테이너의 뜻과 여섯 가지 컨테이너의 쓰임새
> - Group Box와 Frame으로 Widget을 묶는 방법
> - Tool Box, Tab Widget, Stacked Widget으로 여러 페이지를 만드는 방법
> - Scroll Area로 큰 Widget을 스크롤해서 보는 방법

## 13.1 Container란

Container는 <b>다른 widget들을 포함할 수 있는 widget</b>입니다. 2장에서 배운 '부모-자식 관계'에서 부모 역할을 하도록 만들어진 Widget입니다. 컨테이너를 옮기면 안의 Widget이 함께 움직이고, 컨테이너를 숨기거나 disable하면 안의 Widget도 함께 숨겨지거나 disable됩니다(5장).

| 컨테이너 | 설명 |
|---|---|
| <b>QGroupBox, QFrame</b> | 여러 widget을 하나의 frame에 그룹으로 관리 |
| <b>QToolBox, QTabWidget,<br>QStackedWidget</b> | 동시에 표현해야 할 항목이 많을 경우 여러 페이지에 배치 → 한 번에 한 페이지만 보여 줌<br>• QStackedWidget: Qt Designer에서는 상단에 페이지 이동을 위한 화살표 버튼이 보이나 실행 시 사라짐. 사용자가 페이지를 직접 선택 불가하고 보통 QComboBox나 QList와 연동 사용<br>• 위의 세 가지 widget은 마우스 오른 클릭 → '다음으로 변형' 메뉴에서 서로 호환 가능 |
| <b>QScrollArea</b> | 여러 widget을 스크롤 가능한 하나의 Frame 안에 배치<br>• 주로 동적으로 크기가 변경되는 widget을 포함해 사용 → ex) 이미지 Viewer<br>• 객체에 오른 클릭 후 배치 메뉴에서 widget 배치 방식 선택<br>• 자세한 배치 방식은 추후 Layout Widget에서 다룸 (14장) |

Designer에서는 위젯 상자의 <b>Containers</b> 묶음에서 끌어다 놓고, 그 <i>위에</i> 다른 Widget을 끌어다 놓으면 안에 들어갑니다. 코드에서는 Widget을 만들 때 부모로 컨테이너를 주면 됩니다.

## 13.2 QGroupBox — 제목이 있는 묶음 상자

#### ① 역할

테두리와 제목으로 관련 있는 Widget을 묶어 보여 줍니다. 11장과 12장에서 체크 박스와 라디오 버튼을 묶을 때 이미 사용했습니다. 라디오 버튼의 '하나만 선택' 범위를 나누는 데 특히 많이 씁니다.

#### ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>title</b> | 상자 위에 표시되는 제목 | `QGroupBox('제목', 부모)`<br>`setTitle('제목')` |
| <b>checkable</b> | 제목 앞에 체크 박스를 붙인다. 체크를 끄면 상자 안의 Widget이 모두 disable된다. | `setCheckable(True)`<br>`isChecked()`, `toggled(bool)` 시그널 |
| <b>flat</b> | 테두리를 줄여 평평하게 표시 | `setFlat(True)` |

Designer에서는 Group Box를 먼저 놓고 그 <i>위로</i> Widget을 끌어다 놓으면 Group Box가 부모가 됩니다. 안에 든 Widget의 geometry는 창이 아니라 Group Box의 왼쪽 위가 기준입니다.

## 13.3 QFrame — 테두리만 있는 묶음 상자

#### ① 역할

제목 없이 테두리(또는 테두리도 없이)만으로 Widget을 묶습니다. 6장의 QLabel과 9장의 Line에서 본 `frameShape`, `frameShadow`가 바로 QFrame의 속성입니다. QLabel, Line, Stacked Widget, Scroll Area가 모두 QFrame을 물려받았습니다.

#### ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>frameShape</b> | 테두리의 형태 (6.2절의 값들) | `setFrameShape(QFrame.StyledPanel)` |
| <b>frameShadow</b> | 테두리의 입체감 | `setFrameShadow(QFrame.Raised)` |

## 13.4 QToolBox — 제목 줄을 눌러 펼치는 페이지

#### ① 역할

세로로 쌓인 제목 줄(탭) 가운데 하나를 누르면 그 아래로 해당 페이지가 펼쳐지고 나머지는 접힙니다. 좁은 세로 공간에 여러 묶음을 넣을 때 씁니다.

#### ② 주요 함수

| 함수 / 시그널 | 내용 |
|---|---|
| <b>`addItem(페이지widget, '제목')`</b> | 페이지를 하나 추가한다 |
| <b>`setCurrentIndex(번호)`</b> | 펼칠 페이지를 정한다. 번호는 0부터 시작한다. |
| <b>`currentIndex()`, `count()`</b> | 현재 페이지 번호, 전체 페이지 수 |
| <b>`currentChanged(int)` 시그널</b> | 펼쳐진 페이지가 바뀔 때 발생. 새 페이지 번호를 전달 |

## 13.5 QTabWidget — 탭을 눌러 바꾸는 페이지

#### ① 역할

위쪽에 나란히 놓인 탭을 누르면 해당 페이지가 보입니다. 설정 창처럼 내용이 많아 종류별로 나누어 보여 줄 때 가장 흔히 쓰는 컨테이너입니다.

#### ② 주요 함수

| 함수 / 시그널 | 내용 |
|---|---|
| <b>`addTab(페이지widget, '제목')`</b> | 탭(페이지)을 하나 추가한다 |
| <b>`setCurrentIndex(번호)`</b> | 보여 줄 탭을 정한다 |
| <b>`currentIndex()`, `count()`</b> | 현재 탭 번호, 전체 탭 수 |
| <b>`setTabText(번호, '제목')`</b> | 탭의 제목을 바꾼다 |
| <b>`currentChanged(int)` 시그널</b> | 탭이 바뀔 때 발생. 새 탭 번호를 전달 |

## 13.6 QStackedWidget — 겹쳐 놓고 한 장만 보여 주는 페이지

#### ① 역할

여러 페이지를 카드처럼 겹쳐 놓고 한 장만 보여 줍니다. Tab Widget과 달리 <b>페이지를 바꾸는 탭이 없습니다</b>. Designer에서는 상단에 페이지 이동을 위한 화살표 버튼이 보이나 실행 시 사라지고, 사용자가 페이지를 직접 선택할 수 없어 보통 QComboBox나 QList(목록)와 연동해서 사용합니다. 즉 "다른 Widget에서 무엇을 골랐는가에 따라 화면의 일부를 통째로 바꾸고 싶을 때" 씁니다.

#### ② 주요 함수

| 함수 / 시그널 | 내용 |
|---|---|
| <b>`addWidget(페이지widget)`</b> | 페이지를 하나 추가한다 (제목이 없다) |
| <b>`setCurrentIndex(번호)`</b> | 보여 줄 페이지를 정한다. <b>슬롯으로도 쓸 수 있어</b> 번호를 전달하는 시그널에 바로 연결할 수 있다. |
| <b>`currentIndex()`, `count()`</b> | 현재 페이지 번호, 전체 페이지 수 |
| <b>`currentChanged(int)` 시그널</b> | 페이지가 바뀔 때 발생 |

## 13.7 QScrollArea — 스크롤해서 보는 영역

#### ① 역할

여러 widget을 스크롤 가능한 하나의 Frame 안에 배치합니다. 안에 든 Widget이 Scroll Area보다 크면 스크롤 바가 생겨 가려진 부분을 볼 수 있습니다. 큰 그림을 보여 주는 이미지 Viewer가 대표적인 예입니다.

#### ② 주요 함수

| 함수 | 내용 |
|---|---|
| <b>`setWidget(widget)`</b> | 스크롤해서 볼 Widget을 <b>하나</b> 넣는다. 여러 Widget을 넣고 싶으면 빈 QWidget 위에 모두 올린 다음 그 QWidget을 넣는다. |
| <b>`setWidgetResizable(True)`</b> | 안의 Widget 크기를 Scroll Area에 맞춰 자동으로 조절한다 (기본값 False). Designer에서 만들면 True로 설정되어 있다. |

## 13.8 ③ 코드 예제 — 다양한 Container

"[예제 7] 다양한 컨테이너 widget들의 동작을 살펴보고 속성을 파악하자." 이 예제의 화면에는 Tool Box, Tab Widget, Stacked Widget(옆에 목록), Scroll Area, Group Box, Frame이 놓여 있고, 앞의 세 컨테이너에는 '학년'과 '성별' 두 페이지가 들어 있습니다.

🖼️ <b>화면 구성 — ex26_containers / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 560 × 420 · windowTitle: <b>다양한 Container</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| toolBox | QToolBox | geometry: (15, 15, 150, 190) |
| └&nbsp;page | QWidget | 페이지 제목: <b>학년</b> |
| │&nbsp;└&nbsp;radioButton | QRadioButton | text: <b>1학년</b> · geometry: (15, 10, 57, 26) |
| │&nbsp;└&nbsp;radioButton_2 | QRadioButton | text: <b>2학년</b> · geometry: (15, 38, 57, 26) |
| │&nbsp;└&nbsp;radioButton_3 | QRadioButton | text: <b>3학년</b> · geometry: (15, 66, 57, 26) |
| └&nbsp;page_2 | QWidget | 페이지 제목: <b>성별</b> |
| │&nbsp;└&nbsp;radioButton_4 | QRadioButton | text: <b>남자</b> · geometry: (15, 10, 49, 26) |
| │&nbsp;└&nbsp;radioButton_5 | QRadioButton | text: <b>여자</b> · geometry: (15, 38, 49, 26) |
| tabWidget | QTabWidget | geometry: (180, 15, 170, 190) |
| └&nbsp;tab | QWidget | 탭 제목: <b>학년</b> |
| │&nbsp;└&nbsp;radioButton_6 | QRadioButton | text: <b>1학년</b> · geometry: (15, 10, 57, 26) |
| │&nbsp;└&nbsp;radioButton_7 | QRadioButton | text: <b>2학년</b> · geometry: (15, 38, 57, 26) |
| │&nbsp;└&nbsp;radioButton_8 | QRadioButton | text: <b>3학년</b> · geometry: (15, 66, 57, 26) |
| └&nbsp;tab_2 | QWidget | 탭 제목: <b>성별</b> |
| │&nbsp;└&nbsp;radioButton_9 | QRadioButton | text: <b>남자</b> · geometry: (15, 10, 49, 26) |
| │&nbsp;└&nbsp;radioButton_10 | QRadioButton | text: <b>여자</b> · geometry: (15, 38, 49, 26) |
| listWidget | QListWidget | geometry: (365, 15, 60, 190) |
| stackedWidget | QStackedWidget | geometry: (430, 15, 115, 190) |
| └&nbsp;page_3 | QWidget |   |
| │&nbsp;└&nbsp;radioButton_11 | QRadioButton | text: <b>1학년</b> · geometry: (15, 10, 57, 26) |
| │&nbsp;└&nbsp;radioButton_12 | QRadioButton | text: <b>2학년</b> · geometry: (15, 38, 57, 26) |
| │&nbsp;└&nbsp;radioButton_13 | QRadioButton | text: <b>3학년</b> · geometry: (15, 66, 57, 26) |
| └&nbsp;page_4 | QWidget |   |
| │&nbsp;└&nbsp;radioButton_14 | QRadioButton | text: <b>남자</b> · geometry: (15, 10, 49, 26) |
| │&nbsp;└&nbsp;radioButton_15 | QRadioButton | text: <b>여자</b> · geometry: (15, 38, 49, 26) |
| scrollArea | QScrollArea | geometry: (15, 220, 530, 90) |
| └&nbsp;scrollAreaWidgetContents | QWidget |   |
| │&nbsp;└&nbsp;lblBig | QLabel | text: <b>Scroll Area 안에 들어 있는 큰 Label (800 x 200)</b> · geometry: (0, 0, 800, 200) |
| groupBox | QGroupBox | title: <b>GroupBox</b> · geometry: (15, 325, 255, 80) |
| frame | QFrame | geometry: (290, 332, 255, 73) |
| └&nbsp;label | QLabel | text: <b>Frame</b> · geometry: (10, 8, 39, 20) |

📄 <b>[ex26_containers / Main.py](../examples/ex26_containers/Main.py)</b>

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

        # (3) Stacked Widget : 스스로는 페이지를 바꾸는 장치가 없다
        self.listWidget.addItems(['학년', '성별'])
        self.stackedWidget.setFrameShape(QFrame.StyledPanel)
        # 목록에서 고른 줄 번호(0, 1)를 Stacked Widget 의 페이지 번호로 쓴다
        self.listWidget.currentRowChanged.connect(self.stackedWidget.setCurrentIndex)
        self.listWidget.setCurrentRow(0)

        # (4) Scroll Area : 안의 widget 이 더 크면 스크롤 바가 생긴다
        self.lblBig.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.lblBig.setStyleSheet('background-color: lightsteelblue;')

        # (6) Frame : 제목 없이 테두리만 있는 상자
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)

        # 페이지가 바뀔 때 나오는 시그널
        self.toolBox.currentChanged.connect(self.page_changed)
        self.tabWidget.currentChanged.connect(self.page_changed)
        self.stackedWidget.currentChanged.connect(self.page_changed)

    def page_changed(self, index):
        print('현재 페이지 번호 :', index)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 13.9 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 화면 | 컨테이너와 그 안의 페이지·라디오 버튼은 모두 Designer에서 만든다. Tool Box·Tab Widget·Stacked Widget은 처음 놓으면 페이지가 두 개 들어 있고, 페이지 제목은 속성 편집기의 `currentItemText`(Tool Box), `currentTabText`(Tab Widget)에서 바꾼다. 다른 페이지로 넘어가 Widget을 올려놓으려면 Tool Box는 제목 줄을, Tab Widget은 탭을, Stacked Widget은 오른쪽 위의 화살표를 누른다. Scroll Area 안에는 큰 Label(`lblBig`, 800×200)을 놓았다. |
| 21 | Stacked Widget과 함께 쓸 목록(QListWidget). `addItems([…])`로 줄 두 개를 넣었다. 목록 Widget은 이 교재에서 자세히 다루지 않으며, 여기서는 "줄을 고르면 줄 번호를 알려 주는 Widget"으로만 쓴다. |
| 22 | Stacked Widget의 경계가 보이도록 frameShape를 준다(13.3절). |
| 24\~25 | 목록에서 고른 줄이 바뀌면 발생하는 `currentRowChanged(int)` 시그널을 Stacked Widget의 `setCurrentIndex` 슬롯에 바로 연결한다. 0번 줄을 고르면 0번 페이지, 1번 줄을 고르면 1번 페이지가 보인다. 그런 다음 0번 줄을 선택해 둔다. |
| 28\~29 | Scroll Area(530×90) 안의 큰 Label(800×200)을 왼쪽 위로 정렬하고 배경색을 준다. Scroll Area보다 크므로 스크롤 바가 생긴다. |
| 32\~33 | Frame의 테두리 모양을 정한다. Group Box는 안에 아무것도 넣지 않아 빈 상자로 보인다. |
| 36\~41 | 세 컨테이너의 `currentChanged`를 한 슬롯에 연결해, 페이지가 바뀔 때마다 번호를 출력한다. |

## 13.10 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex26_containers.png" width="402" alt="처음 화면 (모두 &#x27;학년&#x27; 페이지)"><br><sub>처음 화면 (모두 &#x27;학년&#x27; 페이지)</sub></td>
<td align="center" valign="bottom"><img src="../images/ex26_containers_b.png" width="402" alt="세 컨테이너에서 &#x27;성별&#x27; 페이지를 고른 뒤"><br><sub>세 컨테이너에서 &#x27;성별&#x27; 페이지를 고른 뒤</sub></td>
</tr>
</table>

<p align="center"><sub>윗줄 왼쪽부터 Tool Box, Tab Widget, 목록 + Stacked Widget. 가운데는 Scroll Area(스크롤 바가 생겼다), 아랫줄은 Group Box와 Frame.</sub></p>

<b>실행 결과 (터미널 출력)</b>

```text
현재 페이지 번호 : 1
현재 페이지 번호 : 1
현재 페이지 번호 : 1
```

Tool Box는 제목 줄을, Tab Widget은 탭을 직접 눌러 페이지를 바꿉니다. Stacked Widget에는 누를 곳이 없고( "화살표 없어짐"), 왼쪽 목록에서 줄을 골라야 바뀝니다.

## 13.11 ⑥ 자주 하는 실수

#### ❌ ① 컨테이너 위에 올렸는데 안에 들어가지 않았다

Designer에서는 Widget을 컨테이너 <i>위로</i> 끌어다 놓아야 하며, 객체 탐색기에서 컨테이너 아래에 들여 써져 있는지로 확인합니다. 안에 들어가지 않은 Widget은 컨테이너를 옮겨도 따라오지 않습니다.

#### ❌ ② 컨테이너 안의 Widget이 엉뚱한 곳에 있거나 보이지 않는다

자식의 좌표는 창이 아니라 <b>컨테이너의 왼쪽 위</b>가 기준입니다. 창 기준 좌표를 그대로 쓰면 컨테이너 밖으로 벗어나 잘려서 보이지 않습니다. Group Box는 맨 위에 제목이 있으므로 y를 20\~25 이상으로 줍니다.

#### ❌ ③ Stacked Widget의 페이지를 바꿀 방법이 없다

Designer에서 보이던 화살표는 실행하면 사라집니다. 목록·콤보 박스·버튼 같은 다른 Widget의 시그널을 `setCurrentIndex`에 연결해야 합니다.

#### ❌ ④ Scroll Area에 스크롤 바가 생기지 않는다

스크롤 바는 안의 Widget이 Scroll Area보다 <b>클 때만</b> 생깁니다. Designer에서 Scroll Area의 `widgetResizable`이 체크되어 있으면 안쪽이 Scroll Area 크기에 맞춰지므로, 체크를 끄고 안쪽(`scrollAreaWidgetContents`)의 크기를 충분히 크게 줍니다.

#### ❌ ⑤ 페이지 번호를 1부터 센다

페이지 번호는 0부터 시작합니다. 페이지가 두 개면 0과 1입니다. 없는 번호를 `setCurrentIndex()`에 넘기면 아무 일도 일어나지 않습니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - Designer에서 Tab Widget에 '동아리' 탭을 추가하고 라디오 버튼을 놓아 보세요. (Tab Widget을 오른쪽 클릭하면 쪽(페이지)을 추가하는 메뉴가 있습니다.)
> - Tab Widget의 탭을 바꾸면 Tool Box의 페이지도 함께 바뀌게 해 보세요. (힌트: `currentChanged`를 `setCurrentIndex`에 연결)
> - Group Box 안에 체크 박스를 두 개 넣고, `self.groupBox.setCheckable(True)`를 추가해 제목의 체크를 껐을 때 어떻게 되는지 보세요.

> <b>📌 13장 핵심 정리</b>
>
> - 컨테이너는 다른 Widget을 담는 Widget이다. 자식을 만들 때 부모로 컨테이너를 준다.
> - Group Box·Frame은 묶음, Tool Box·Tab Widget·Stacked Widget은 여러 페이지, Scroll Area는 스크롤.
> - 페이지 컨테이너는 `setCurrentIndex(번호)`로 페이지를 바꾸고 `currentChanged(int)`로 바뀐 것을 안다. 번호는 0부터.
> - Stacked Widget은 스스로 페이지를 바꾸지 못하므로 다른 Widget과 연동한다.

===================================================== CH 14

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 12장](ch12_qradiobutton.md) &nbsp;|&nbsp; [14장 →](ch14_layout.md)
