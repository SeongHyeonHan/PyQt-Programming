[📚 목차](../README.md) &nbsp;|&nbsp; [← 10장](ch10_qpushbutton.md) &nbsp;|&nbsp; [12장 →](ch12_qradiobutton.md)

# 11장 QCheckBox — 선택/비선택을 표시하는 버튼

> <b>🎯 이 장에서 배우는 것</b>
>
> - 체크 박스의 상태를 읽는 방법 — `isChecked()`와 `checkState()`
> - `toggled` 시그널과 `stateChanged` 시그널의 차이, 3상태(tristate)
> - 여러 버튼의 시그널을 QButtonGroup으로 한 번에 관리하는 방법
> - `findChildren()`으로 컨테이너 안의 체크 박스를 한꺼번에 찾는 방법

## 11.1 ① 역할과 사용 목적

QCheckBox는 <b>여러 개의 선택 사항이 있을 때 특정 사항을 선택/비선택하는 용도로 사용</b>합니다. 네모 칸을 누를 때마다 체크(✓)가 생기거나 없어집니다. "약관에 동의합니다", "자동 로그인", 취미 고르기처럼 <b>각 항목을 따로따로 켜고 끌 수 있는</b> 경우에 씁니다. 여러 개를 동시에 체크할 수 있다는 점이 12장의 라디오 버튼과 다릅니다.

QPushButton의 checkable 속성으로 버튼 형태의 checkbox를 구현할 수 있습니다(10장의 toggle 버튼). 즉 체크 박스는 "모양이 다른 toggle 버튼"이고, 그래서 10장에서 배운 `toggled(bool)`, `clicked(bool)`, `isChecked()`, `setChecked()`를 그대로 쓸 수 있습니다.

## 11.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>tristate</b> | check box 상태를 3상태로 만듦 → 선택도 비선택도 아닌 경우 활용<br>0: Unchecked, 1: PartiallyChecked, 2: Checked | `setTristate(True)`<br>`isTristate()` |

| 시그널 | 내용 | 슬롯이 받는 값 |
|---|---|---|
| <b>stateChanged</b> | check box의 상태가 변할 때 시그널 생성 | 상태 번호 0 / 1 / 2 (int) |
| <b>toggled</b> | tristate True 시 0→1(True), 2→0(False) 발생 → 1→2는 발생하지 않음 | 체크 여부 True / False (bool) |

| 메서드 | 내용 | 짝이 되는 '값 바꾸기' 함수 |
|---|---|---|
| <b>isChecked()</b> | check box의 현재 상태를 획득 → True / False | `setChecked(True/False)` |
| <b>checkState()</b> | check box의 현재 상태를 획득 → 0 / 1 / 2 | `setCheckState(Qt.Checked)` |

> [!NOTE]
> <b>설명 — 상태 번호 대신 이름 쓰기</b>
>
> PyQt에서 이미 정의된 enum 상수를 사용한다 → PyQt5.QtCore를 import해서 사용한다.
>
> ```python
> from PyQt5.QtCore import Qt
> # Qt.Checked, Qt.PartiallyChecked 의 형태로 사용
> ```

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>tristate(3상태)</b> — 체크 박스가 '체크 안 됨 / 부분 체크 / 체크됨' 세 가지 상태를 갖는 것. 부분 체크는 네모 칸이 채워진 모양으로 표시됩니다. 예를 들어 '전체 선택' 체크 박스에서 아래 항목 중 일부만 선택되어 있을 때 씁니다.
> - <b>enum 상수</b> — 숫자에 이름을 붙여 둔 것. 코드에 `2`라고 쓰는 것보다 `Qt.Checked`라고 쓰면 뜻이 분명합니다. `Qt.Unchecked`는 0, `Qt.PartiallyChecked`는 1, `Qt.Checked`는 2입니다.

> [!TIP]
> <b>더 알아보기</b>
>
> - 부분 체크 상태(1)일 때 `isChecked()`는 True입니다. '완전히 꺼진 상태가 아니면 True'라고 기억하면 됩니다(아래 예제 출력으로 확인).
> - 체크 박스 옆의 글자는 QPushButton과 마찬가지로 `setText()`로 바꾸고 `text()`로 읽습니다.

## 11.3 ③ 코드 예제 — QCheckBox 시그널과 메서드 이해

"[예제 3] 다음 예제를 통해 QCheckBox를 이해하라."

- stateChanged 시그널과 toggled 시그널의 차이를 이해하라.
- check 박스에 체크한 언어들을 label에 표시하는 프로그램 작성
- 체크가 되거나 해제가 되면 메시지는 변경되어야 함 — 초기 상태 구동 시와 선택된 항목이 없을 시 "나는 사용할 수 있는 언어가 없다" 출력
- 네 개의 체크 박스는 하나의 슬롯에 연결 가능

화면은 두 부분으로 되어 있습니다. 위쪽 상자에는 3상태 체크 박스 하나(`chk3State`), 아래쪽 상자에는 메시지 Label(`lblMsg`)과 언어 체크 박스 네 개(`chkC`, `chkCpp`, `chkJava`, `chkPython`)가 있습니다. 테두리와 제목이 있는 상자는 Group Box라는 컨테이너로, 13장에서 자세히 배웁니다.

🖼️ <b>화면 구성 — ex20_checkbox / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 360 × 230 · windowTitle: <b>QCheckBox 연습</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| grpState | QGroupBox | title: <b>toggle/stateChanged 차이</b> · geometry: (15, 10, 330, 65) |
| └&nbsp;chk3State | QCheckBox | text: <b>3 state</b> · geometry: (20, 30, 65, 26) |
| grpLang | QGroupBox | title: <b>나는 할 수 있다</b> · geometry: (15, 90, 330, 120) |
| └&nbsp;lblMsg | QLabel | text: <b>나는 사용할 수 있는 언어가 없다</b> · geometry: (15, 25, 300, 20) |
| └&nbsp;chkC | QCheckBox | text: <b>C</b> · geometry: (20, 55, 34, 26) |
| └&nbsp;chkCpp | QCheckBox | text: <b>C++</b> · geometry: (180, 55, 48, 26) |
| └&nbsp;chkJava | QCheckBox | text: <b>Java</b> · geometry: (20, 85, 54, 26) |
| └&nbsp;chkPython | QCheckBox | text: <b>Python</b> · geometry: (180, 85, 69, 26) |

📄 <b>[ex20_checkbox / Main.py](../examples/ex20_checkbox/Main.py)</b>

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

        # ---------- (1) toggled 와 stateChanged 의 차이 ----------
        self.chk3State.setTristate(True)          # 3가지 상태를 갖게 한다
        self.chk3State.toggled.connect(self.chk3State_Toggled)
        self.chk3State.stateChanged.connect(self.chk3State_StateChanged)

        # ---------- (2) 체크한 언어를 Label에 표시 ----------
        # 네 개의 체크 박스를 하나의 슬롯에 연결한다
        self.chkC.toggled.connect(self.Use_Lang)
        self.chkCpp.toggled.connect(self.Use_Lang)
        self.chkJava.toggled.connect(self.Use_Lang)
        self.chkPython.toggled.connect(self.Use_Lang)
        self.Use_Lang()                            # 처음 메시지를 표시한다

    def chk3State_Toggled(self, checked):
        print('toggled', checked)

    def chk3State_StateChanged(self, state):
        print('state changed', state)
        print('checkState()', self.chk3State.checkState())
        print('isChecked()', self.chk3State.isChecked())

    def Use_Lang(self):
        langs = []
        if self.chkC.isChecked():
            langs.append('C')
        if self.chkCpp.isChecked():
            langs.append('C++')
        if self.chkJava.isChecked():
            langs.append('Java')
        if self.chkPython.isChecked():
            langs.append('Python')

        if langs:
            self.lblMsg.setText('나는 ' + ', '.join(langs) + ' 언어를 사용할 수 있다')
        else:
            self.lblMsg.setText('나는 사용할 수 있는 언어가 없다')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 11.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 화면 | Designer에서 Group Box 두 개(`grpState`, `grpLang`)를 놓고, 체크 박스와 Label을 그 <i>위로</i> 끌어다 놓는다. 화면 구성표에서 한 칸 들여 쓴 줄이 Group Box 안에 든 Widget이다. 안에 든 Widget의 geometry는 Group Box의 왼쪽 위가 기준이다. |
| 20 | `setTristate(True)`로 3상태로 만든다. Designer의 속성 편집기에서 `tristate`에 체크해도 같다. |
| 21\~22 | 같은 체크 박스의 두 시그널을 서로 다른 슬롯에 연결해 언제 무엇이 발생하는지 비교한다. |
| 26\~29 | 체크 박스 네 개의 `toggled`를 <b>하나의 슬롯</b> `Use_Lang`에 연결한다. 어느 것을 눌러도 같은 함수가 실행된다. |
| 30 | 슬롯은 보통의 메서드이기도 하므로 직접 호출할 수 있다. 프로그램이 시작할 때 한 번 불러서 처음 메시지("…언어가 없다")를 표시한다. |
| 32\~33 | `toggled(bool)`이 전달하는 체크 여부를 `checked`로 받는다. |
| 35\~38 | `stateChanged(int)`가 전달하는 상태 번호를 `state`로 받고, 두 메서드로 현재 상태를 읽어 출력한다. |
| 40\~49 | 빈 리스트 `langs`를 만들고, 체크 박스를 하나씩 `isChecked()`로 검사해서 체크된 언어 이름을 추가한다. |
| 51\~54 | 리스트가 비어 있지 않으면 `', '.join(langs)`로 이름들을 쉼표로 이어 붙여 메시지를 만든다. 비어 있으면 "없다" 메시지를 표시한다. (`if langs:`는 "리스트에 항목이 하나라도 있으면"이라는 뜻이다.) |

## 11.5 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex20_checkbox.png" width="262" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex20_checkbox_p.png" width="262" alt="3 state를 한 번 클릭 (부분 체크)"><br><sub>3 state를 한 번 클릭 (부분 체크)</sub></td>
<td align="center" valign="bottom"><img src="../images/ex20_checkbox_b.png" width="262" alt="C와 Python을 체크"><br><sub>C와 Python을 체크</sub></td>
</tr>
</table>

위쪽의 3 state 체크 박스를 세 번 클릭했을 때의 출력입니다.

<b>실행 결과 (터미널 출력)</b>

```text
# 3 state 체크 박스 클릭 (1번째)
toggled True
state changed 1
checkState() 1
isChecked() True
# 3 state 체크 박스 클릭 (2번째)
state changed 2
checkState() 2
isChecked() True
# 3 state 체크 박스 클릭 (3번째)
toggled False
state changed 0
checkState() 0
isChecked() False
```

| 클릭 | 상태 변화 | 발생한 시그널 |
|---|---|---|
| <b>1번째</b> | 0 → 1 (부분 체크) | toggled(True), stateChanged(1) |
| <b>2번째</b> | 1 → 2 (체크) | stateChanged(2)만 발생. toggle 시그널 발생 안 함, isChecked()는 True, checkState()는 2 |
| <b>3번째</b> | 2 → 0 (체크 안 됨) | toggled(False), stateChanged(0) |

2번째 클릭에서 `toggled`가 발생하지 않는 이유는, `toggled`가 'True/False가 바뀔 때'만 발생하기 때문입니다. 상태 1과 2는 둘 다 True이므로 바뀐 것이 없습니다.

> [!NOTE]
> <b>정리 — 무엇을 쓸까?</b>
>
> - <b>tristate 사용:</b>`stateChanged()` 시그널, `checkState()` 메서드 사용
> - <b>tristate 미사용:</b>`toggled()` 시그널, `isChecked()` 메서드 사용

## 11.6 시그널의 그룹 관리 — QButtonGroup

모두 동일한 check box를 별도로 관리 → 비효율적. 예제 3에서는 같은 연결을 네 번 썼습니다. 체크 박스가 20개라면 20줄을 써야 합니다.

```python
self.chkC.toggled.connect(self.Use_Lang)
self.chkCpp.toggled.connect(self.Use_Lang)
self.chkJava.toggled.connect(self.Use_Lang)
self.chkPython.toggled.connect(self.Use_Lang)
```

<b>QButtonGroup 클래스를 사용하여 그룹화</b>하면 연결을 한 줄로 줄일 수 있습니다.

#### ① 역할

QButtonGroup은 여러 버튼(체크 박스, 라디오 버튼, 푸시 버튼)을 한 묶음으로 관리하는 객체입니다. 화면에 보이는 Widget이 아니라 버튼들을 '명단'으로 묶어 주는 보이지 않는 관리자입니다. 그래서 Group Box처럼 테두리가 생기지는 않습니다.

#### ② Designer에서 그룹 만들기

1. 묶을 체크 박스 4개를 모두 선택한다. (<kbd>Ctrl</kbd>을 누른 채 하나씩 클릭)
2. 오른쪽 클릭 → <b>단추 그룹에 할당</b> → <b>새 단추 그룹</b>을 선택한다.
3. 객체 탐색기에 `buttonGroup`(클래스 QButtonGroup)이 생긴 것을 확인한다.

> [!WARNING]
> <b>주의 — exclusive 속성</b>
>
> check box 4개를 동일 그룹으로 할당하면, <b>exclusive 속성의 기본이 True → Radio 버튼처럼 동작</b>합니다. 즉 하나를 체크하면 나머지가 해제됩니다. 여러 개를 함께 체크할 수 있어야 하므로 객체 탐색기에서 `buttonGroup`을 선택하고 속성 편집기의 `exclusive`를 꺼야 합니다. 코드에서는 `setExclusive(False)`입니다.

#### ③ 주요 시그널과 함수

| 시그널 | 내용 |
|---|---|
| <b>buttonClicked<br>buttonPressed<br>buttonReleased<br>buttonToggled</b> | QButtonGroup 객체가 생성하는 시그널. 시그널을 발생시키며 <b>해당 시그널을 발생시킨 객체를 인자로 넘겨준다.</b><br> `buttonToggled`는 슬롯 호출 시 시그널을 발생시킨 버튼 객체와 check 상태를 전달한다. |

| 함수 | 내용 |
|---|---|
| <b>`QButtonGroup(부모)`</b> | 그룹 객체를 만든다 |
| <b>`addButton(버튼)`</b> | 버튼을 그룹에 넣는다 |
| <b>`setExclusive(True/False)`</b> | 하나만 선택되게 할지 여부 (기본값 True) |
| <b>`buttons()`</b> | 그룹에 든 버튼들의 리스트 |
| <b>`checkedButton()`</b> | (exclusive일 때) 선택된 버튼. 없으면 None |

#### ④ 코드 예제

버튼 그룹을 쓰면 연결이 다음 한 줄로 줄어듭니다.

```python
self.buttonGroup.buttonToggled.connect(self.Use_Lang)
```

🖼️ <b>화면 구성 — ex21_buttongroup / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 360 × 150 · windowTitle: <b>시그널의 그룹 관리</b> · 버튼 그룹: <b>buttonGroup</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| groupBox | QGroupBox | title: <b>나는 할 수 있다</b> · geometry: (15, 10, 330, 120) |
| └&nbsp;lblMsg | QLabel | text: <b>나는 사용할 수 있는 언어가 없다</b> · geometry: (15, 25, 300, 20) |
| └&nbsp;chkC | QCheckBox | text: <b>C</b> · 버튼 그룹: <b>buttonGroup</b> · geometry: (20, 55, 34, 26) |
| └&nbsp;chkCpp | QCheckBox | text: <b>C++</b> · 버튼 그룹: <b>buttonGroup</b> · geometry: (180, 55, 48, 26) |
| └&nbsp;chkJava | QCheckBox | text: <b>Java</b> · 버튼 그룹: <b>buttonGroup</b> · geometry: (20, 85, 54, 26) |
| └&nbsp;chkPython | QCheckBox | text: <b>Python</b> · 버튼 그룹: <b>buttonGroup</b> · geometry: (180, 85, 69, 26) |

📄 <b>[ex21_buttongroup / Main.py](../examples/ex21_buttongroup/Main.py)</b>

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

        # 체크 박스 4개는 Designer에서 buttonGroup 이라는 버튼 그룹으로 묶어 두었다
        self.buttonGroup.setExclusive(False)       # 여러 개를 함께 체크할 수 있게

        # 연결은 그룹에 한 번만 하면 된다
        self.buttonGroup.buttonToggled.connect(self.Use_Lang)

    def Use_Lang(self, button, checked):
        # button : 시그널을 발생시킨 버튼 객체,  checked : 체크 상태
        print(button.text(), checked)

        langs = []
        for chk in self.buttonGroup.buttons():     # 그룹에 든 버튼을 차례로
            if chk.isChecked():
                langs.append(chk.text())

        if langs:
            self.lblMsg.setText('나는 ' + ', '.join(langs) + ' 언어를 사용할 수 있다')
        else:
            self.lblMsg.setText('나는 사용할 수 있는 언어가 없다')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 화면 | 체크 박스 4개를 위 ②의 순서대로 <b>단추 그룹에 할당</b>해 둔다. 화면 구성표의 '버튼 그룹: buttonGroup'이 그 표시이다. 그룹의 이름이 `buttonGroup`이므로 Main.py에서 `self.buttonGroup`으로 쓴다. |
| 20 | exclusive를 꺼서 여러 개를 함께 체크할 수 있게 한다. 위 주의 상자처럼 Designer의 속성 편집기에서 꺼 두었다면 이 줄은 없어도 된다. |
| 23 | <b>연결은 한 번.</b> 그룹 안의 어떤 버튼이 toggle되어도 `Use_Lang`이 실행된다. |
| 25\~27 | 슬롯은 인자를 두 개 받는다. `button`은 시그널을 발생시킨 체크 박스 객체, `checked`는 그 체크 상태이다. `button.text()`로 어느 것이 눌렸는지 알 수 있다. |
| 29\~32 | `self.buttonGroup.buttons()`로 그룹에 든 체크 박스를 차례로 꺼내 검사한다. 예제 3처럼 `if`를 네 번 쓸 필요가 없다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex21_buttongroup.png" width="360" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex21_buttongroup_b.png" width="360" alt="C 체크 → Java 체크 → C 해제"><br><sub>C 체크 → Java 체크 → C 해제</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
C True
Java True
C False
```

## 11.7 QCheckBox 활용 2 — 확인 버튼과 findChildren()

"[예제 5] 확인 버튼을 누르면 선택된 내용을 출력하도록 변경해 보자." 이번에는 체크할 때마다 메시지가 바뀌는 것이 아니라, <b>확인 버튼을 눌렀을 때</b> 한 번만 표시합니다.

- 확인 버튼 클릭 시 어떤 checkbox가 체크되어 있나 판단이 필요함
- QT의 widget은 배열로 생성할 수가 없음
  - 방법 1: list를 만들어 checkbox 객체를 추가하고 for문으로 체크 여부 판단
  - 방법 2: QObject의 findChildren() 메서드 활용
- `부모widget.findChildren(widget)` → 부모에 포함된 widget을 list로 반환
- `.findChildren()` 메서드와 comprehension을 사용하여 구현

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>findChildren(클래스)</b> — 어떤 Widget 안에 들어 있는 자식 Widget 중에서 지정한 클래스의 것만 모두 찾아 리스트로 돌려주는 함수. `self.groupBox.findChildren(QCheckBox)`는 "groupBox 안의 체크 박스 전부"입니다. C는 대문자입니다.
> - <b>comprehension(컴프리헨션)</b> — 리스트를 한 줄로 만드는 Python 문법. `[표현식 for 변수 in 목록 if 조건]`은 "목록에서 하나씩 꺼내, 조건에 맞는 것만, 표현식으로 바꿔 새 리스트를 만든다"는 뜻입니다.

#### 방법 1 — list를 직접 만들기

```python
chk_list = [self.chkC, self.chkCpp, self.chkJava, self.chkPython]
list_checkbox = []
for chkbox in chk_list:
    if chkbox.isChecked():
        list_checkbox.append(chkbox.text())
```

#### 방법 2 — findChildren()과 comprehension

방법 1의 다섯 줄이 한 문장이 됩니다.

```python
def btnOK_Click(self):
    list_checkbox = [chkbox.text() for chkbox in self.groupBox.findChildren(QCheckBox) if (chkbox.isChecked())]

    if list_checkbox :
        self.lblMsg.setText(f'나는 {",".join(list_checkbox)} 언어를 사용할 수 있다.')
    else :
        self.lblMsg.setText('나는 사용할 수 있는 언어가 없다.')
```

🖼️ <b>화면 구성 — ex22_findchildren / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 360 × 190 · windowTitle: <b>QCheckBox 활용 2</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| groupBox | QGroupBox | title: <b>나는 할 수 있다</b> · geometry: (15, 10, 330, 90) |
| └&nbsp;chkC | QCheckBox | text: <b>C</b> · geometry: (20, 30, 34, 26) |
| └&nbsp;chkCpp | QCheckBox | text: <b>C++</b> · geometry: (180, 30, 48, 26) |
| └&nbsp;chkJava | QCheckBox | text: <b>Java</b> · geometry: (20, 58, 54, 26) |
| └&nbsp;chkPython | QCheckBox | text: <b>Python</b> · geometry: (180, 58, 69, 26) |
| lblMsg | QLabel | text: <b>언어를 고르고 확인을 누르세요</b> · geometry: (20, 110, 320, 20) |
| btnOK | QPushButton | text: <b>확인</b> · geometry: (255, 140, 90, 32) |

📄 <b>[ex22_findchildren / Main.py](../examples/ex22_findchildren/Main.py)</b>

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

        self.btnOK.clicked.connect(self.btnOK_Click)

    def btnOK_Click(self):
        # groupBox 안의 QCheckBox 를 모두 찾아, 체크된 것의 글자만 모은다
        list_checkbox = [chkbox.text()
                         for chkbox in self.groupBox.findChildren(QCheckBox)
                         if chkbox.isChecked()]

        if list_checkbox:
            self.lblMsg.setText(f'나는 {",".join(list_checkbox)} 언어를 사용할 수 있다.')
        else:
            self.lblMsg.setText('나는 사용할 수 있는 언어가 없다.')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 19 | 이번에는 체크 박스에는 아무것도 연결하지 않고, 확인 버튼의 `clicked`만 연결한다. |
| 23\~25 | comprehension. 읽는 순서는 가운데 → 끝 → 처음이다. ① `self.groupBox.findChildren(QCheckBox)`로 체크 박스 리스트를 얻어 하나씩 `chkbox`에 꺼내고 ② `chkbox.isChecked()`가 True인 것만 골라 ③ `chkbox.text()`(글자)를 새 리스트에 담는다. 괄호 안에서는 줄을 나누어 써도 된다. |
| 27\~28 | `f'…{값}…'`은 문자열 중간에 값을 끼워 넣는 f-문자열이다. `",".join(list_checkbox)`는 리스트의 글자들을 쉼표로 이어 붙인다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex22_findchildren.png" width="360" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex22_findchildren_b.png" width="360" alt="C++와 Python을 체크하고 확인 클릭"><br><sub>C++와 Python을 체크하고 확인 클릭</sub></td>
</tr>
</table>

이 방법은 체크 박스의 objectName을 하나도 쓰지 않습니다. 그래서 Group Box 안에 체크 박스를 더 추가해도 <b>코드를 고칠 필요가 없습니다</b>.

## 11.8 ⑥ 자주 하는 실수

#### ❌ ① 3상태 체크 박스에서 toggled만 연결했다

부분 체크(1) → 체크(2)로 바뀔 때는 `toggled`가 발생하지 않아 그 변화를 놓칩니다. tristate를 쓸 때는 `stateChanged`와 `checkState()`를 씁니다.

#### ❌ ② 버튼 그룹에 넣었더니 체크 박스가 하나만 체크된다

QButtonGroup의 exclusive 기본값이 True이기 때문입니다. `setExclusive(False)`(Designer에서는 buttonGroup의 exclusive 속성 끄기)를 해 줍니다.

#### ❌ ③ 그룹 시그널의 슬롯 인자 개수가 맞지 않는다

`buttonToggled`는 값 두 개(버튼 객체, 체크 상태)를, `buttonClicked`는 값 하나(버튼 객체)를 전달합니다. 슬롯의 인자를 그에 맞게 `(self, button, checked)` 또는 `(self, button)`으로 씁니다.

#### ❌ ④ findChildren의 철자를 틀렸다

<b>터미널 출력</b>

```text
AttributeError: 'QWidget' object has no attribute 'findchildren'
```

`findChildren`의 C는 대문자입니다. 또 괄호 안에는 `QCheckBox`처럼 클래스 이름을 따옴표 없이 쓰며, 그 클래스를 import해 두어야 합니다.

#### ❌ ⑤ findChildren이 엉뚱한 체크 박스까지 찾는다

`self.findChildren(QCheckBox)`처럼 창 전체에서 찾으면 다른 곳의 체크 박스도 모두 포함됩니다. 찾고 싶은 것들만 Group Box 같은 컨테이너에 넣고 `self.groupBox.findChildren(…)`으로 그 안에서만 찾습니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - `ex20`의 Group Box에 'JavaScript' 체크 박스를 추가해 보세요. 고칠 곳이 몇 군데인가요? 같은 일을 `ex22`에서 하면 몇 군데인가요?
> - `ex21`의 20번째 줄을 지우고 실행해서 체크 박스가 어떻게 동작하는지 확인해 보세요.
> - `ex22`에 '모두 해제' 버튼을 추가해 보세요. (힌트: `for` 문과 `setChecked(False)`)

> <b>📌 11장 핵심 정리</b>
>
> - QCheckBox는 항목을 각각 선택/해제한다. 상태는 `isChecked()`(True/False) 또는 `checkState()`(0/1/2)로 읽는다.
> - tristate를 쓰면 `stateChanged`와 `checkState()`, 안 쓰면 `toggled`와 `isChecked()`.
> - QButtonGroup으로 묶으면 연결을 한 번만 하면 되고, 슬롯은 시그널을 발생시킨 버튼 객체를 받는다. 체크 박스에는 `setExclusive(False)`가 필요하다.
> - `부모.findChildren(클래스)`는 부모 안의 해당 Widget을 리스트로 돌려준다.

===================================================== CH 12

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 10장](ch10_qpushbutton.md) &nbsp;|&nbsp; [12장 →](ch12_qradiobutton.md)
