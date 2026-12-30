[📚 목차](../README.md) &nbsp;|&nbsp; [← 11장](ch11_qcheckbox.md) &nbsp;|&nbsp; [13장 →](ch13_container.md)

# 12장 QRadioButton — 여러 개 중 하나만 고르는 버튼

> <b>🎯 이 장에서 배우는 것</b>
>
> - 라디오 버튼이 '하나만 선택'되는 원리 — autoExclusive와 부모
> - 서로 다른 질문의 라디오 버튼이 섞이는 문제와 두 가지 해결책
> - 선택된 항목을 알아내는 방법

## 12.1 ① 역할과 사용 목적

QRadioButton은 <b>여러 개의 선택 사항 중 하나만 선택 가능한 경우에 사용</b>합니다. 동그란 칸을 누르면 점이 찍히고, 같은 묶음의 다른 버튼은 자동으로 해제됩니다. 학년, 성별, 결제 방법처럼 답이 하나뿐인 질문에 씁니다.

<b>같은 부모를 가진 radio button은 동시에 하나만 선택 가능</b>합니다.

## 12.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>autoExclusive</b> | • 같은 부모를 가진 버튼은 하나만 check되도록 선택<br>• QRadioButton은 기본으로 True<br>• QAbstractButton 속성임 → QPushButton, QCheckBox 등에도 존재 | `setAutoExclusive(True/False)` |

속성과 시그널은 QCheckBox Widget과 동일합니다. 다만 3state가 없으므로 <b>stateChanged 시그널과 checkState() 메서드가 존재하지 않습니다</b>.

| 자주 쓰는 것 | 내용 |
|---|---|
| <b>`isChecked()`</b> | 선택되어 있으면 True |
| <b>`setChecked(True)`</b> | 코드에서 선택한다. 프로그램을 시작할 때 기본 선택을 정해 둘 때 쓴다. |
| <b>`text()`</b> | 버튼 옆의 글자 |
| <b>`toggled(bool)` 시그널</b> | 선택되거나 해제될 때 발생. 다른 버튼을 누르면 '새로 선택된 버튼(True)'과 '해제된 버튼(False)'에서 각각 발생한다. |
| <b>`clicked(bool)` 시그널</b> | 사용자가 그 버튼을 눌렀을 때 발생 |

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>QAbstractButton</b> — 모든 버튼(QPushButton, QCheckBox, QRadioButton)의 공통 부모 클래스. 10장에서 배운 text, checkable, checked, autoRepeat, shortcut 속성과 clicked·pressed·released·toggled 시그널은 사실 이 클래스의 것이어서 세 버튼에서 똑같이 쓸 수 있습니다. autoExclusive의 기본값은 QRadioButton만 True이고 QPushButton과 QCheckBox는 False입니다(실행해서 확인).

## 12.3 ③ 코드 예제 — 학년과 성별 고르기

"[예제6] 확인을 누르면 학년과 성별이 출력되도록 프로그램을 작성하라." 창에 학년(1학년, 2학년, 3학년)과 성별(남자, 여자) 라디오 버튼이 있고, 확인을 누르면 선택된 항목에 대해 `lblMsg`에 메시지를 출력합니다.

### 1. 다음 UI의 문제점은?

먼저 라디오 버튼 다섯 개를 그냥 한 창에 놓아 봅니다. Main.py는 3.7절의 기본 틀 그대로이고 더 쓸 코드가 없습니다(예제 폴더 `ex23_radio_problem`).

🖼️ <b>화면 구성 — ex23_radio_problem / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 90 · windowTitle: <b>문제가 있는 UI</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| label | QLabel | text: <b>학년:</b> · geometry: (15, 17, 28, 20) |
| radioButton | QRadioButton | text: <b>1학년</b> · geometry: (60, 15, 57, 26) |
| radioButton_2 | QRadioButton | text: <b>2학년</b> · geometry: (135, 15, 57, 26) |
| radioButton_3 | QRadioButton | text: <b>3학년</b> · geometry: (210, 15, 57, 26) |
| label_2 | QLabel | text: <b>성별:</b> · geometry: (15, 52, 28, 20) |
| radioButton_4 | QRadioButton | text: <b>남자</b> · geometry: (60, 50, 49, 26) |
| radioButton_5 | QRadioButton | text: <b>여자</b> · geometry: (135, 50, 49, 26) |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex23_radio_problem.png" width="259" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex23_radio_problem_b.png" width="259" alt="2학년을 클릭"><br><sub>2학년을 클릭</sub></td>
<td align="center" valign="bottom"><img src="../images/ex23_radio_problem_c.png" width="259" alt="이어서 여자를 클릭"><br><sub>이어서 여자를 클릭</sub></td>
</tr>
</table>

<p align="center"><sub>'여자'를 고르는 순간 '2학년'이 해제되어 버린다.</sub></p>

<b>문제점:</b> 다섯 버튼의 부모가 모두 창의 `centralwidget`으로 같습니다. 같은 부모를 가진 라디오 버튼은 하나만 선택되므로, 학년과 성별을 <b>동시에 고를 수 없습니다</b>. 해결책은 두 가지입니다.

- <b>1. 버튼 그룹으로 관리</b> (11.6절의 QButtonGroup)
- <b>2. 컨테이너 widget에 배치</b> (13장의 Group Box 등)

### 2. 해결책 1 — 버튼 그룹으로 관리

아래 코드는 학년 버튼들을 `btnGrpGrade`, 성별 버튼들을 `btnGrpGender`라는 버튼 그룹으로 묶고, 그룹의 `buttonClicked` 시그널을 사용합니다.

```python
class Form(QMainWindow , Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.year = '1학년'
        self.gender = '남자'
        self.setupUi(self)

        self.btnOK.clicked.connect(self.btnOK_Click)
        # Todo : radio 버튼의 시그널 슬롯 연결
        self.btnGrpGrade.buttonClicked.connect(self.btnGrade_Click)
        self.btnGrpGender.buttonClicked.connect(self.btnGender_Click)

    def btnOK_Click(self):
        self.lblMsg.setText('{} {} 입니다.'.format(self.year, self.gender))

    def btnGrade_Click(self,radio_btn):
        self.year = radio_btn.text()

    def btnGender_Click(self,radio_btn):
        self.gender = radio_btn.text()
```

아래는 이 코드를 실행하는 데 필요한 화면 구성표와 전체 Main.py입니다. 처음 화면에서 두 버튼을 미리 선택해 두는 두 줄(26\~27번째 줄)을 더했습니다.

🖼️ <b>화면 구성 — ex24_radio_group / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 130 · windowTitle: <b>QRadioButton - 버튼 그룹</b> · 버튼 그룹: <b>btnGrpGrade</b>, <b>btnGrpGender</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| label | QLabel | text: <b>학년:</b> · geometry: (15, 17, 28, 20) |
| rdoGrade1 | QRadioButton | text: <b>1학년</b> · 버튼 그룹: <b>btnGrpGrade</b> · geometry: (60, 15, 57, 26) |
| rdoGrade2 | QRadioButton | text: <b>2학년</b> · 버튼 그룹: <b>btnGrpGrade</b> · geometry: (135, 15, 57, 26) |
| rdoGrade3 | QRadioButton | text: <b>3학년</b> · 버튼 그룹: <b>btnGrpGrade</b> · geometry: (210, 15, 57, 26) |
| label_2 | QLabel | text: <b>성별:</b> · geometry: (15, 52, 28, 20) |
| rdoMale | QRadioButton | text: <b>남자</b> · 버튼 그룹: <b>btnGrpGender</b> · geometry: (60, 50, 49, 26) |
| rdoFemale | QRadioButton | text: <b>여자</b> · 버튼 그룹: <b>btnGrpGender</b> · geometry: (135, 50, 49, 26) |
| lblMsg | QLabel | geometry: (15, 90, 170, 20) |
| btnOK | QPushButton | text: <b>확인</b> · geometry: (200, 84, 85, 32) |

📄 <b>[ex24_radio_group / Main.py](../examples/ex24_radio_group/Main.py)</b>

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

        self.year = '1학년'
        self.gender = '남자'

        # 해결책 1 : 버튼 그룹으로 관리한다
        #   학년 버튼 3개 -> btnGrpGrade,  성별 버튼 2개 -> btnGrpGender (Designer에서 지정)

        # 변수의 처음 값과 화면이 같도록 미리 선택해 둔다
        self.rdoGrade1.setChecked(True)
        self.rdoMale.setChecked(True)

        self.btnOK.clicked.connect(self.btnOK_Click)
        # radio 버튼의 시그널 슬롯 연결
        self.btnGrpGrade.buttonClicked.connect(self.btnGrade_Click)
        self.btnGrpGender.buttonClicked.connect(self.btnGender_Click)

    def btnOK_Click(self):
        self.lblMsg.setText('{} {} 입니다.'.format(self.year, self.gender))

    def btnGrade_Click(self, radio_btn):
        self.year = radio_btn.text()

    def btnGender_Click(self, radio_btn):
        self.gender = radio_btn.text()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 12.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 19\~20 | 선택된 학년과 성별을 기억할 변수. `self.`을 붙였으므로 클래스 안의 모든 메서드에서 쓸 수 있다. |
| 화면 | 라디오 버튼 다섯 개의 부모는 모두 같다(문제의 UI와 같은 상황). 대신 Designer에서 학년 버튼 3개를 선택해 단추 그룹에 할당하고 그룹 이름을 `btnGrpGrade`로, 성별 버튼 2개도 같은 방법으로 `btnGrpGender`로 정한다(11.6절). QButtonGroup의 exclusive 기본값이 True이므로 <b>그룹마다 하나씩</b> 선택된다. 이제 부모가 같아도 서로 영향을 주지 않는다. |
| 26\~27 | 변수의 처음 값('1학년', '남자')과 화면이 일치하도록 두 버튼을 미리 선택해 둔다. 이 줄이 없으면 아무것도 고르지 않은 화면에서 확인을 눌러도 "1학년 남자"가 나와 어색하다. |
| 31\~32 | 그룹의 `buttonClicked`를 슬롯에 연결한다. 그룹 안의 어느 버튼이 눌려도 실행된다. |
| 34\~35 | `'{} {} 입니다.'.format(a, b)`는 두 `{}` 자리에 a와 b를 차례로 넣은 문자열을 만든다. |
| 37\~41 | 슬롯은 눌린 라디오 버튼 객체를 `radio_btn`으로 받는다. `radio_btn.text()`가 곧 '2학년', '여자' 같은 글자이므로 변수에 저장해 둔다. |

## 12.5 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex24_radio_group_a.png" width="300" alt="처음 화면에서 확인 클릭"><br><sub>처음 화면에서 확인 클릭</sub></td>
<td align="center" valign="bottom"><img src="../images/ex24_radio_group_b.png" width="300" alt="3학년·여자를 고르고 확인 클릭"><br><sub>3학년·여자를 고르고 확인 클릭</sub></td>
</tr>
</table>

<p align="center"><sub>학년과 성별이 따로따로 하나씩 선택된다.</sub></p>

### 해결책 2 — 컨테이너 widget에 배치

"같은 부모를 가진 라디오 버튼끼리만" 하나가 선택되므로, 학년 버튼과 성별 버튼의 <b>부모를 다르게</b> 해 주면 됩니다. 학년 버튼은 '학년' Group Box 안에, 성별 버튼은 '성별' Group Box 안에 넣습니다. 화면에 테두리가 생겨 사용자가 보기에도 구분이 분명해집니다.

🖼️ <b>화면 구성 — ex25_radio_container / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 190 · windowTitle: <b>QRadioButton - 컨테이너</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| grpGrade | QGroupBox | title: <b>학년</b> · geometry: (15, 10, 270, 55) |
| └&nbsp;rdoGrade1 | QRadioButton | text: <b>1학년</b> · geometry: (15, 25, 57, 26) |
| └&nbsp;rdoGrade2 | QRadioButton | text: <b>2학년</b> · geometry: (100, 25, 57, 26) |
| └&nbsp;rdoGrade3 | QRadioButton | text: <b>3학년</b> · geometry: (185, 25, 57, 26) |
| grpGender | QGroupBox | title: <b>성별</b> · geometry: (15, 75, 270, 55) |
| └&nbsp;rdoMale | QRadioButton | text: <b>남자</b> · geometry: (15, 25, 49, 26) |
| └&nbsp;rdoFemale | QRadioButton | text: <b>여자</b> · geometry: (100, 25, 49, 26) |
| lblMsg | QLabel | geometry: (15, 147, 170, 20) |
| btnOK | QPushButton | text: <b>확인</b> · geometry: (200, 141, 85, 32) |

📄 <b>[ex25_radio_container / Main.py](../examples/ex25_radio_container/Main.py)</b>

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

        # 해결책 2 : 컨테이너 widget 에 나누어 배치한다
        #   학년 버튼 3개 -> grpGrade,  성별 버튼 2개 -> grpGender (Designer에서 배치)
        self.rdoGrade1.setChecked(True)
        self.rdoMale.setChecked(True)

        self.btnOK.clicked.connect(self.btnOK_Click)

    def checked_text(self, container):
        # container 안의 라디오 버튼 중 선택된 것의 글자를 돌려준다
        for rdo in container.findChildren(QRadioButton):
            if rdo.isChecked():
                return rdo.text()
        return ''

    def btnOK_Click(self):
        year = self.checked_text(self.grpGrade)
        gender = self.checked_text(self.grpGender)
        self.lblMsg.setText('{} {} 입니다.'.format(year, gender))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 화면 | Designer에서 '학년' Group Box(`grpGrade`) 위에 라디오 버튼 3개를, '성별' Group Box(`grpGender`) 위에 2개를 올려놓는다. 부모가 서로 다르므로 학년과 독립적으로 선택된다. 버튼 그룹도, 추가 연결도 필요 없다. |
| 26\~31 | 컨테이너를 넘겨받아 그 안의 라디오 버튼을 `findChildren()`(11.7절)으로 찾고, 선택된 것의 글자를 돌려주는 함수. 슬롯이 아니라 다른 메서드가 불러 쓰는 보조 함수이다. |
| 33\~36 | 확인을 누른 <b>그때</b> 두 Group Box에서 선택된 글자를 읽어 온다. 값을 미리 변수에 저장해 둘 필요가 없다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex25_radio_container.png" width="300" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex25_radio_container_b.png" width="300" alt="2학년·여자를 고르고 확인 클릭"><br><sub>2학년·여자를 고르고 확인 클릭</sub></td>
</tr>
</table>

| 비교 | 해결책 1: 버튼 그룹 | 해결책 2: 컨테이너 |
|---|---|---|
| <b>화면</b> | 변화 없음 (그룹은 보이지 않는다) | 테두리와 제목이 생긴다 |
| <b>선택된 값 알아내기</b> | 그룹 시그널이 버튼 객체를 전달 / `checkedButton()` | 컨테이너에서 `findChildren()`으로 찾기 |
| <b>어울리는 경우</b> | 화면 모양을 바꾸고 싶지 않을 때, 눌릴 때마다 반응해야 할 때 | 사용자에게 묶음을 눈으로 보여 주고 싶을 때 |

두 방법을 함께 써도 됩니다. Group Box 안에 넣어 화면을 구분하고, 버튼 그룹으로 시그널을 한 번에 받는 방식입니다.

## 12.6 ⑥ 자주 하는 실수

#### ❌ ① 다른 질문의 라디오 버튼을 고르면 앞의 선택이 풀린다

이 장의 '문제가 있는 UI'입니다. 부모가 같은 라디오 버튼은 모두 한 묶음입니다. 버튼 그룹으로 나누거나 서로 다른 컨테이너에 넣습니다. Designer에서는 라디오 버튼을 Group Box <i>위에 겹쳐 놓기만</i> 하고 안에 넣지 않은 경우에도 생깁니다. 객체 탐색기에서 라디오 버튼이 Group Box 아래에 들여 써져 있는지 확인합니다.

#### ❌ ② 라디오 버튼에 checkState()나 stateChanged를 쓴다

<b>터미널 출력</b>

```text
AttributeError: 'QRadioButton' object has no attribute 'checkState'
```

라디오 버튼에는 3state가 없습니다. `isChecked()`와 `toggled`를 씁니다.

#### ❌ ③ 아무것도 선택하지 않은 경우를 생각하지 않았다

라디오 버튼은 처음에 모두 꺼져 있습니다. 이 상태에서 선택된 버튼을 찾으면 결과가 없습니다(`checkedButton()`은 None). 기본 선택을 `setChecked(True)`로 정해 두거나, 선택이 없을 때의 처리를 넣습니다.

#### ❌ ④ toggled 슬롯이 두 번씩 실행되는 것 같다

라디오 버튼 하나를 누르면 새로 선택된 버튼에서 `toggled(True)`, 해제된 버튼에서 `toggled(False)`가 각각 발생합니다. 모든 버튼의 toggled를 한 슬롯에 연결했다면 두 번 실행되는 것이 정상입니다. 슬롯에서 `if checked:`로 True일 때만 처리하거나, 버튼 그룹의 `buttonClicked`를 씁니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - `ex24`에 '4학년' 라디오 버튼을 추가해 보세요.
> - `ex24`에서 확인 버튼 없이, 라디오 버튼을 누르는 즉시 메시지가 바뀌게 고쳐 보세요.
> - `ex25`의 `checked_text`를 comprehension으로 다시 써 보세요.

> <b>📌 12장 핵심 정리</b>
>
> - QRadioButton은 여러 개 중 하나만 고를 때 쓴다. 같은 부모의 라디오 버튼은 하나만 선택된다(autoExclusive).
> - 서로 다른 질문은 버튼 그룹(QButtonGroup) 또는 컨테이너(Group Box 등)로 나눈다.
> - 3state가 없으므로 `stateChanged`와 `checkState()`는 없다. `toggled`와 `isChecked()`를 쓴다.

===================================================== CH 13

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 11장](ch11_qcheckbox.md) &nbsp;|&nbsp; [13장 →](ch13_container.md)
