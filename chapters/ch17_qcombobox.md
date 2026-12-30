[📚 목차](../README.md) &nbsp;|&nbsp; [← 16장](ch16_qlineedit.md) &nbsp;|&nbsp; [18장 →](ch18_qspinbox.md)

# 17장 QComboBox — 목록에서 하나 고르기

> <b>🎯 이 장에서 배우는 것</b>
>
> - 콤보 박스에 항목을 넣고, 선택된 항목을 읽는 방법
> - 네 가지 시그널의 차이와 `[type]`으로 시그널을 고르는 방법
> - editable 콤보 박스

## 17.1 ① 역할과 사용 목적

QComboBox는 <b>최소 공간을 차지하며 옵션 목록을 제공하는 widget</b>입니다.

- 현재 선택 항목을 표시하며 버튼을 누르면 선택 가능한 목록이 팝업된다.
- 사용자가 항목을 수정할 수 있음 → QValidator 사용 가능
- (Designer에서) widget을 더블 클릭하여 항목 추가 가능

라디오 버튼(12장)도 여러 개 중 하나를 고르지만 선택지가 모두 화면에 펼쳐져 자리를 많이 차지합니다. 지역, 학과, 글꼴처럼 선택지가 많을 때는 한 줄만 차지하는 콤보 박스가 알맞습니다. 13장에서 본 것처럼 Stacked Widget의 페이지를 바꾸는 데에도 자주 씁니다.

## 17.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>duplicatesEnabled</b> | 사용자 입력 시 중복 항목 허용 여부 | `setDuplicatesEnabled(True)` |
| <b>editable</b> | 사용자가 수정을 허용할지 여부 → 글자 입력 시 자동 포커싱 | `setEditable(True)` |
| <b>insertPolicy</b> | 사용자가 추가한 아이템을 어디에 표시할지 여부 | `setInsertPolicy(QComboBox.InsertAtTop)` 등. 기본값은 맨 아래(`InsertAtBottom`) |

속성 이름은 s가 들어간 `duplicatesEnabled`입니다.

| 메서드 | 내용 |
|---|---|
| <b>addItem(str)</b> | 현재 combo box에 item 추가 |
| <b>addItems(리스트)</b> | 현재 combo box에 여러 개의 item 추가 |
| <b>count()</b> | 현재 combo box의 항목의 개수 |
| <b>currentIndex()</b> | 현재 선택된 항목의 index (0부터 시작) |
| <b>currentText()</b> | 현재 선택된 항목의 text |
| <b>`setCurrentIndex(번호)`</b> | 코드에서 항목을 선택한다 |
| <b>`itemText(번호)`</b> | 해당 번호 항목의 글자 |
| <b>`clear()`</b> | 모든 항목을 지운다 |

`additem`, `additems`처럼 소문자로만 쓰면 안 되고, 코드에서는 `addItem`, `addItems`(I가 대문자)로 써야 합니다.

#### QComboBox의 주요 시그널

| 시그널 | 내용 |
|---|---|
| <b>activated(QString)<br>activated(int)</b> | combo box에서 항목 선택 시 발생<br>선택 변경 없어도 발생 |
| <b>currentIndexChanged(QString)<br>currentIndexChanged(int)</b> | 선택 항목이 변경되었을 시 발생 |
| <b>currentTextChanged(QString)</b> | 현재 항목의 text 변경 시 발생<br>edit 시나 선택 시 |
| <b>highlighted(QString)<br>highlighted(int)</b> | combo box를 클릭하여 popup list가 highlight 시 |

QString 또는 int를 인자로 전달하는 시그널 선택은 <b>[type]</b>을 사용합니다.

```python
self.cmb.currentIndexChanged['QString'].connect(self.slot_text)    # 글자를 전달하는 쪽
self.cmb.currentIndexChanged['int'].connect(self.slot_index)       # 번호를 전달하는 쪽
```

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>index(인덱스)</b> — 항목의 순서 번호. 첫 번째 항목이 0입니다.
> - <b>QString</b> — Qt의 문자열 자료형. Python에서는 보통의 문자열(str)로 받습니다.
> - <b>같은 이름, 다른 인자의 시그널</b> — `activated`처럼 이름은 같은데 글자를 전달하는 것과 번호를 전달하는 것 두 가지가 있는 경우, 대괄호 안에 type을 적어 어느 쪽인지 고릅니다. 적지 않으면 번호(int) 쪽이 선택됩니다.
> - <b>highlight</b> — 펼쳐진 목록에서 마우스가 올라가 강조 표시된 항목. 아직 선택한 것은 아닙니다.

## 17.3 ③ 코드 예제 — QComboBox 시그널의 이해

"[예제4] 다음 프로그램을 통해 QComboBox의 시그널을 이해하라."

- <b>currentIndexChanged 시그널</b>: Editable 속성 무관하게 item 선택이 변경되면 발생
- <b>currentTextChanged</b>: Editable 속성 무관하게 item의 text가 변경되면 발생
  - Editable True: 사용자의 입력에 의해 text 변경
  - Editable False: 사용자의 item 선택 변경에 따라 표시되는 text 변경

이 예제의 화면에는 콤보 박스 네 개(activate, highlight, Editable:False, Editable:True)와 'Editable: True인 combo box의 method' 버튼이 있습니다. 첫 번째는 activated, 두 번째는 highlighted, 세 번째와 네 번째는 currentIndexChanged와 currentTextChanged 시그널을 살펴봅니다.

🖼️ <b>화면 구성 — ex34_combobox / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 220 · windowTitle: <b>QComboBox 시그널의 이해</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;formLayout | 폼 Layout |   |
| │&nbsp;└&nbsp;label | QLabel | 0행 0열 · text: <b>activate</b> |
| │&nbsp;└&nbsp;cmbActivate | QComboBox | 0행 1열 |
| │&nbsp;└&nbsp;label_2 | QLabel | 1행 0열 · text: <b>highlight</b> |
| │&nbsp;└&nbsp;cmbHighlight | QComboBox | 1행 1열 |
| │&nbsp;└&nbsp;label_3 | QLabel | 2행 0열 · text: <b>Editable:False</b> |
| │&nbsp;└&nbsp;cmbNoEdit | QComboBox | 2행 1열 |
| │&nbsp;└&nbsp;label_4 | QLabel | 3행 0열 · text: <b>Editable:True</b> |
| │&nbsp;└&nbsp;cmbEdit | QComboBox | 3행 1열 |
| └&nbsp;btnMethod | QPushButton | text: <b>Editable: True인 combo box의 method</b> |

📄 <b>[ex34_combobox / Main.py](../examples/ex34_combobox/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtWidgets import *

ITEMS = ['item1', 'item2', 'item3']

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

        self.cmbEdit.setEditable(True)             # 사용자가 직접 입력할 수 있다
        for cmb in (self.cmbActivate, self.cmbHighlight,
                    self.cmbNoEdit, self.cmbEdit):
            cmb.addItems(ITEMS)                    # 항목 3개를 한 번에 추가

        # 같은 이름의 시그널이 두 가지일 때는 [type] 으로 고른다
        self.cmbActivate.activated['QString'].connect(self.on_activated_text)
        self.cmbActivate.activated['int'].connect(self.on_activated_index)
        self.cmbHighlight.highlighted['QString'].connect(self.on_highlighted)

        self.cmbNoEdit.currentIndexChanged['int'].connect(self.on_index_changed)
        self.cmbNoEdit.currentTextChanged.connect(self.on_text_changed)
        self.cmbEdit.currentIndexChanged['int'].connect(self.on_index_changed)
        self.cmbEdit.currentTextChanged.connect(self.on_text_changed)

        self.btnMethod.clicked.connect(self.btnMethod_clicked)

    def on_activated_text(self, text):
        print('activated(QString) :', text)

    def on_activated_index(self, index):
        print('activated(int) :', index)

    def on_highlighted(self, text):
        print('highlighted :', text)

    def on_index_changed(self, index):
        print('currentIndexChanged :', index)

    def on_text_changed(self, text):
        print('currentTextChanged :', text)

    def btnMethod_clicked(self):
        print('count() :', self.cmbEdit.count())
        print('currentIndex() :', self.cmbEdit.currentIndex())
        print('currentText() :', self.cmbEdit.currentText())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 17.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 21 | 콤보 박스 네 개 중 마지막 것만 `setEditable(True)`로 직접 입력할 수 있게 한다. |
| 22\~24 | 네 콤보 박스에 차례로 `addItems(ITEMS)`로 항목 세 개를 넣는다. 괄호로 묶은 `(a, b, c, d)`는 튜플로, `for` 문에서 리스트처럼 하나씩 꺼낼 수 있다. |
| 27\~28 | `activated`의 두 가지를 각각 다른 슬롯에 연결한다. 항목을 고르면 글자와 번호가 모두 출력된다. |
| 29 | `highlighted`의 글자 쪽. |
| 31\~34 | Editable이 False인 것과 True인 것에 같은 두 슬롯을 연결해 차이를 비교한다. `currentTextChanged`는 한 가지뿐이라 type을 적지 않는다. |
| 53\~56 | 버튼을 누르면 Editable 콤보 박스의 항목 수, 현재 번호, 현재 글자를 출력한다. |

## 17.5 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex34_combobox.png" width="300" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex34_combobox_b.png" width="300" alt="세 번째에서 item2 선택 · 네 번째에 X 입력"><br><sub>세 번째에서 item2 선택 · 네 번째에 X 입력</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
# Editable:False 콤보 박스에서 item2 를 선택
currentIndexChanged : 1
currentTextChanged : item2
# Editable:True 콤보 박스에 'X' 를 한 글자 입력
currentTextChanged : item1X
# 버튼 클릭
count() : 3
currentIndex() : 0
currentText() : item1X
```

- Editable:False에서 item2를 고르면 번호가 0→1로 바뀌어 `currentIndexChanged`가, 표시 글자가 바뀌어 `currentTextChanged`가 모두 발생한다.
- Editable:True에 글자를 한 자 입력하면 선택된 항목(번호)은 그대로이므로 `currentTextChanged`<b>만</b> 발생한다. `currentIndex()`는 0인데 `currentText()`는 입력한 글자가 붙은 `item1X`이다.
- 직접 해 볼 것: activate 콤보 박스에서 <b>이미 선택된 item1을 다시</b> 고르면 `activated`는 발생한다( 선택 변경 없어도 발생). 같은 동작을 Editable:False에서 하면 아무것도 출력되지 않는다.
- 직접 해 볼 것: highlight 콤보 박스를 펼치고 마우스를 항목 위로 움직이기만 해도 `highlighted`가 출력된다.

> [!TIP]
> <b>더 알아보기</b>
>
> - Editable 콤보 박스에 새 글자를 입력하고 <kbd>Enter</kbd>를 누르면 그 글자가 새 항목으로 목록에 추가됩니다. 어디에 추가될지가 insertPolicy, 같은 글자를 또 추가할 수 있는지가 duplicatesEnabled입니다.
> - `activated`와 `highlighted`는 사용자의 조작으로만 발생합니다. 코드에서 `setCurrentIndex()`로 바꿀 때는 `currentIndexChanged`와 `currentTextChanged`만 발생합니다.
> - PyQt6에서는 글자를 전달하는 `['QString']` 쪽이 없어졌습니다. 번호를 받아 `itemText(번호)`로 글자를 얻거나, `currentTextChanged`, `textActivated`, `textHighlighted` 시그널을 씁니다.

## 17.6 ⑥ 자주 하는 실수

#### ❌ ① 슬롯이 글자를 받을 줄 알았는데 숫자가 온다

`self.cmb.activated.connect(self.slot)`처럼 type을 적지 않으면 번호(int)를 전달하는 쪽이 연결됩니다. 글자가 필요하면 `activated['QString']`을 쓰거나, 슬롯 안에서 `self.cmb.currentText()`로 읽습니다.

#### ❌ ② 항목을 넣는 순간 슬롯이 실행된다

빈 콤보 박스에 첫 항목을 넣으면 선택이 '없음(−1)'에서 0번으로 바뀌므로 `currentIndexChanged`가 발생합니다. 시그널을 먼저 연결하고 항목을 나중에 넣으면 프로그램이 시작하자마자 슬롯이 실행됩니다. 이 예제처럼 <b>항목을 먼저 넣고 연결을 나중에</b> 합니다.

#### ❌ ③ 번호와 글자를 헷갈린다

`currentIndex()`는 0부터 시작하는 번호, `currentText()`는 글자입니다. 항목이 하나도 없으면 번호는 −1, 글자는 빈 문자열입니다.

#### ❌ ④ addItem과 addItems를 바꿔 썼다

`addItem('사과')`는 글자 하나, `addItems(['사과', '배'])`는 리스트를 받습니다. `addItems('사과')`처럼 리스트가 아닌 글자를 넘기면 `TypeError`가 납니다(실행해서 확인).

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - 콤보 박스에서 고른 글자를 Label에 표시하는 프로그램을 만들어 보세요.
> - 13장 `ex26`의 목록(QListWidget)을 콤보 박스로 바꿔, 콤보 박스로 Stacked Widget의 페이지를 바꾸게 해 보세요. (힌트: `currentIndexChanged['int']`를 `setCurrentIndex`에 연결)

> <b>📌 17장 핵심 정리</b>
>
> - QComboBox는 좁은 자리에서 목록 중 하나를 고르게 한다. `addItem`/`addItems`로 넣고 `currentIndex()`/`currentText()`로 읽는다.
> - activated는 사용자가 고를 때마다, currentIndexChanged는 선택이 실제로 바뀔 때, currentTextChanged는 표시 글자가 바뀔 때, highlighted는 목록에서 강조될 때 발생한다.
> - 인자가 다른 같은 이름의 시그널은 `시그널['QString']`, `시그널['int']`로 고른다.

===================================================== CH 18

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 16장](ch16_qlineedit.md) &nbsp;|&nbsp; [18장 →](ch18_qspinbox.md)
