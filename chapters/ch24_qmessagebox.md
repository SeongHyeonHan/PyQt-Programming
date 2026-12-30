[📚 목차](../README.md) &nbsp;|&nbsp; [← 23장](ch23_qfiledialog.md) &nbsp;|&nbsp; [25장 →](ch25_qdialog.md)

# 24장 QMessageBox — 알리고 물어보는 창

> <b>🎯 이 장에서 배우는 것</b>
>
> - 메시지 박스를 띄우는 두 가지 방법(static function, property-based API)
> - 아이콘 네 가지와 Standard Button, Button Role
> - 사용자가 누른 버튼을 알아내는 방법
> - 입력 검사와 메시지 박스를 함께 쓰는 로그인 창 만들기

## 24.1 ① 역할과 사용 목적

<b>사용자에게 알림을 주거나 질문을 하고 답변을 받기 위한 dialog</b>입니다. '저장했습니다', '정말 지울까요?' 같은 창입니다. 메시지 박스는 다음 부분으로 이루어집니다.

| 부분 | 내용 |
|---|---|
| <b>WindowTitle</b> | 창의 제목 |
| <b>Icon</b> | 왼쪽의 그림. 미리 정해진(Predefined) icon 또는 사용자(User) icon |
| <b>Text</b> | 간단한 메시지 (가장 중요한 한 줄) |
| <b>InformativeText</b> | 추가 정보를 제공하는 메시지 |
| <b>Standard Button</b> | Save, Discard, Cancel처럼 미리 준비된 버튼들 |
| <b>DetailedText</b> | 자세한 정보. 'Show Details…' 버튼을 눌러야 펼쳐진다 |

QMessageBox를 표시하기 위한 방법은 두 가지입니다.

- <b>Static function 사용법</b>: 한 줄로 띄운다. 편리하기는 하나 property-based API를 사용하는 것보다 활용성이 떨어진다.
- <b>Property-based API 사용법</b> → 권장되는 방식. QMessageBox의 객체를 생성하여 사용 → 원하는 속성을 설정할 수 있다. Message box를 표시하기 위해 `exec()` 메서드를 사용한다.

## 24.2 ② 아이콘과 버튼

### 기본 아이콘

QMessageBox는 심각 레벨에 따라 다음과 같이 4개의 icon을 제공합니다.

| Icon 관련 상수 | 내용 | static 메서드 |
|---|---|---|
| <b>QMessageBox.Question</b> | 질문을 하고 있음을 의미 (물음표) | `question()` |
| <b>QMessageBox.Information</b> | 평범한 정보 알림을 의미 (i 표시) | `information()` |
| <b>QMessageBox.Warning</b> | 처리할 수 있는 경고를 의미 (느낌표 삼각형) | `warning()` |
| <b>QMessageBox.Critical</b> | critical한(심각한) 문제 발생을 의미 (X 표시) | `critical()` |
| <b>QMessageBox.NoIcon</b> | 아이콘 없음 | — |

QPixmap 클래스를 사용하여 사용자 아이콘도 쓸 수 있습니다(`setIconPixmap()`).

### Button Role과 Standard Buttons

QMessageBox는 버튼의 처리 방법을 위해 <b>Button Role</b>(버튼의 역할)을 제공합니다. 버튼의 정렬과 default button, escape button 결정 시에도 사용됩니다.

- default button: <kbd>Enter</kbd> 키를 누를 때 동작, escape button: <kbd>Esc</kbd> 키를 누를 때 동작

| ButtonRole | 내용 | StandardButton |
|---|---|---|
| <b>InvalidRole</b> | invalid Button | NoButton |
| <b>AcceptRole</b> | dialog를 수락 | Ok, Open, Save, SaveAll, Retry, Ignore |
| <b>RejectRole</b> | dialog를 거부 | Cancel, Close, Abort |
| <b>DestructiveRole</b> | dialog를 그냥 닫는 것은 위험함 | Discard |
| <b>ActionRole</b> | dialog를 닫지 않고 작업을 수행 |   |
| <b>ResetRole</b> | reset과 같은 동작 | Reset, RestoreDefaults |
| <b>ApplyRole</b> | apply와 같은 동작 | Apply |
| <b>HelpRole</b> | help를 호출 | Help |
| <b>YesRole</b> | yes/no 물음에 긍정 | Yes, YesToAll |
| <b>NoRole</b> | yes/no 물음에 부정 | No, NoToAll |

코드에서는 `QMessageBox.Ok`, `QMessageBox.Yes`처럼 앞에 클래스 이름을 붙여 쓰고, 버튼을 여러 개 놓을 때는 `QMessageBox.Yes | QMessageBox.No`처럼 `|`로 묶습니다.

## 24.3 ② 주요 함수

### static 메서드

```python
QMessageBox.about(parent, title, text)
QMessageBox.aboutQt(parent, title)
```

간단한 about box(프로그램 정보 창)를 표시합니다. 리턴은 없습니다.

```python
QMessageBox.critical(parent, title, text, buttons, default button)
QMessageBox.information(parent, title, text, buttons, default button)
QMessageBox.question(parent, title, text, buttons, default button)
QMessageBox.warning(parent, title, text, buttons, default button)
```

- 편리하게 Message Box를 만들 수 있는 QMessageBox의 static 메서드
- 리턴: <b>선택된 키(버튼)를 QMessageBox.StandardButton enum으로 리턴</b> → `if r == QMessageBox.Yes:`처럼 비교한다

| 파라미터 | 내용 |
|---|---|
| <b>parent</b> | Message box의 parent. 보통 `self` |
| <b>title</b> | title에 표시될 문자열 |
| <b>text</b> | 표시할 메시지 |
| <b>buttons</b> | Message box에 표시할 버튼을 선택. 생략하면 Ok 하나 (question은 Yes와 No) |
| <b>default button</b> | 'Enter' 키가 눌리면 동작할 기본 버튼 설정 |

### property-based API의 주요 메서드

| 메서드 | 내용 |
|---|---|
| <b>setWindowTitle(str)</b> | Message box의 title에 표시될 문자열 |
| <b>setText(str)</b> | Message box에 표시될 문자열 |
| <b>setIcon(QMessageBox.Icon)</b> | Message box에 predefined icon 삽입 |
| <b>setIconPixmap(QPixmap)</b> | Message box에 사용자 icon 표시 |
| <b>setInformativeText(str)</b> | 보조 메시지 출력 |
| <b>setStandardButtons(StandardButton)</b> | Message box에 Standard Button 표시 |
| <b>setDefaultButton(StandardButton)</b> | Enter 입력 시 기본 동작 버튼 지정 |
| <b>setEscapeButton(StandardButton)</b> | ESC 입력 시 기본 동작 버튼 지정 |
| <b>setDetailedText(str)</b> | detail area에 표시할 문자열 |
| <b>addButton(str, ButtonRole)</b> | 사용자 정의 버튼 추가. QPushButton을 리턴 |
| <b>clickedButton()</b> | Message box에서 클릭된 버튼 리턴 (QAbstractButton) |
| <b>buttonRole(QAbstractButton)</b> | 해당 버튼의 ButtonRole을 리턴 |
| <b>`exec_()`</b> | 메시지 박스를 modal로 띄우고, 닫힐 때까지 기다린다. 눌린 Standard Button을 리턴 |

## 24.4 ③ 코드 예제

"다음 예제를 통하여 QMessageBox의 Static 메서드와 property based API 사용법을 이해하라." 왼쪽 Group Box의 버튼 네 개는 static function으로, 오른쪽의 버튼들은 property-based API로 메시지 박스를 띄웁니다. 오른쪽의 critical \~ warning 버튼은 <b>static function과 동일한 모양이 되도록</b> property-based API를 이용하여 작성합니다.

🖼️ <b>화면 구성 — ex43_messagebox / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 400 × 300 · windowTitle: <b>QMessageBox의 이해</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| horizontalLayout | 수평 Layout |   |
| └&nbsp;groupBox | QGroupBox | title: <b>static function</b> |
| │&nbsp;└&nbsp;verticalLayout | 수직 Layout |   |
| │&nbsp;│&nbsp;└&nbsp;btnCritical | QPushButton | text: <b>critical</b> |
| │&nbsp;│&nbsp;└&nbsp;btnInformation | QPushButton | text: <b>information</b> |
| │&nbsp;│&nbsp;└&nbsp;btnQuestion | QPushButton | text: <b>question</b> |
| │&nbsp;│&nbsp;└&nbsp;btnWarning | QPushButton | text: <b>warning</b> |
| └&nbsp;groupBox_2 | QGroupBox | title: <b>property-based</b> |
| │&nbsp;└&nbsp;verticalLayout_2 | 수직 Layout |   |
| │&nbsp;│&nbsp;└&nbsp;btnProperty | QPushButton | text: <b>property-based API</b> |
| │&nbsp;│&nbsp;└&nbsp;btnCritical2 | QPushButton | text: <b>critical</b> |
| │&nbsp;│&nbsp;└&nbsp;btnInformation2 | QPushButton | text: <b>information</b> |
| │&nbsp;│&nbsp;└&nbsp;btnQuestion2 | QPushButton | text: <b>question</b> |
| │&nbsp;│&nbsp;└&nbsp;btnWarning2 | QPushButton | text: <b>warning</b> |
| │&nbsp;│&nbsp;└&nbsp;btnUser | QPushButton | text: <b>사용자 버튼 추가</b> |

📄 <b>[ex43_messagebox / Main.py](../examples/ex43_messagebox/Main.py)</b>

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

        # ---------- static function ----------
        self.btnCritical.clicked.connect(self.static_critical)
        self.btnInformation.clicked.connect(self.static_information)
        self.btnQuestion.clicked.connect(self.static_question)
        self.btnWarning.clicked.connect(self.static_warning)

        # ---------- property-based API ----------
        self.btnProperty.clicked.connect(self.prop_api)
        self.btnCritical2.clicked.connect(self.prop_critical)
        self.btnInformation2.clicked.connect(self.prop_information)
        self.btnQuestion2.clicked.connect(self.prop_question)
        self.btnWarning2.clicked.connect(self.prop_warning)
        self.btnUser.clicked.connect(self.user_button)

    # ===== static function : 한 줄로 메시지 박스를 띄우고 누른 버튼을 돌려받는다 =====
    def static_critical(self):
        r = QMessageBox.critical(self, 'critical', '심각한 문제가 발생했습니다.',
                                 QMessageBox.Retry | QMessageBox.Abort,
                                 QMessageBox.Retry)
        if r == QMessageBox.Retry:
            print('Retry 를 눌렀습니다')
        else:
            print('Abort 를 눌렀습니다')

    def static_information(self):
        r = QMessageBox.information(self, 'information', '저장했습니다.')
        print('information :', r == QMessageBox.Ok)

    def static_question(self):
        r = QMessageBox.question(self, 'question', '저장하시겠습니까?',
                                 QMessageBox.Yes | QMessageBox.No,
                                 QMessageBox.No)
        if r == QMessageBox.Yes:
            print('Yes 를 눌렀습니다')
        else:
            print('No 를 눌렀습니다')

    def static_warning(self):
        r = QMessageBox.warning(self, 'warning', '저장하지 않은 내용이 있습니다.',
                                QMessageBox.Ok | QMessageBox.Cancel)
        print('warning :', r == QMessageBox.Ok)

    # ===== property-based API : 객체를 만들고 속성을 하나씩 정한 뒤 exec_() =====
    def prop_api(self):
        msg = QMessageBox(self)
        msg.setWindowTitle('WindowTitle: 타이틀')
        msg.setText('Text: 간단한 메시지 입니다')
        msg.setInformativeText('InformativeText: 추가 정보제공 메시지')
        msg.setDetailedText('DetailedText\n자세한 정보는 이곳에 출력 가능')
        msg.setIcon(QMessageBox.Critical)
        msg.setStandardButtons(QMessageBox.Save | QMessageBox.Discard
                               | QMessageBox.Cancel)
        msg.setDefaultButton(QMessageBox.Save)       # Enter 키
        msg.setEscapeButton(QMessageBox.Cancel)      # Esc 키
        r = msg.exec_()
        print('Save :', r == QMessageBox.Save)

    def show_box(self, icon, title, text, buttons):
        # static function 과 같은 모양의 메시지 박스를 property-based 로 만든다
        msg = QMessageBox(self)
        msg.setIcon(icon)
        msg.setWindowTitle(title)
        msg.setText(text)
        msg.setStandardButtons(buttons)
        return msg.exec_()

    def prop_critical(self):
        r = self.show_box(QMessageBox.Critical, 'critical',
                          '심각한 문제가 발생했습니다.',
                          QMessageBox.Retry | QMessageBox.Abort)
        print('Retry :', r == QMessageBox.Retry)

    def prop_information(self):
        self.show_box(QMessageBox.Information, 'information',
                      '저장했습니다.', QMessageBox.Ok)

    def prop_question(self):
        r = self.show_box(QMessageBox.Question, 'question',
                          '저장하시겠습니까?', QMessageBox.Yes | QMessageBox.No)
        print('Yes :', r == QMessageBox.Yes)

    def prop_warning(self):
        r = self.show_box(QMessageBox.Warning, 'warning',
                          '저장하지 않은 내용이 있습니다.',
                          QMessageBox.Ok | QMessageBox.Cancel)
        print('Ok :', r == QMessageBox.Ok)

    def user_button(self):
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Information)
        msg.setWindowTitle('사용자 버튼 만들기')
        msg.setText('사용자 버튼 만드는 법')
        # addButton(글자, ButtonRole) 은 만들어진 QPushButton 을 돌려준다
        btnCancel = msg.addButton('User Cancel', QMessageBox.RejectRole)
        btnAbort = msg.addButton(QMessageBox.Abort)          # 표준 버튼도 추가 가능
        btnOk = msg.addButton('User OK', QMessageBox.AcceptRole)
        msg.exec_()

        clicked = msg.clickedButton()                # 눌린 버튼 객체
        if clicked == btnOk:
            print('User OK 를 눌렀습니다')
        elif clicked == btnCancel:
            print('User Cancel 을 눌렀습니다')
        else:
            print('Abort 를 눌렀습니다')
        print('AcceptRole 인가 :', msg.buttonRole(clicked) == QMessageBox.AcceptRole)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 24.5 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 20\~31 | 버튼 열 개를 각각의 슬롯에 연결한다. |
| 34\~41 | <b>static function.</b> `QMessageBox.critical(부모, 제목, 메시지, 버튼들, 기본 버튼)`. Retry와 Abort 두 버튼을 놓고 Retry를 기본 버튼으로 정했다. 사용자가 버튼을 누를 때까지 이 줄에서 기다렸다가, 눌린 버튼을 `r`로 돌려받아 `QMessageBox.Retry`와 비교한다. |
| 43\~45 | 버튼을 생략하면 Ok 하나만 나온다. 알리기만 하면 될 때는 돌려받은 값을 쓰지 않아도 된다. |
| 47\~54 | 질문에는 Yes와 No를 놓는다. 실수로 Enter를 눌러도 안전하도록 No를 기본 버튼으로 했다. |
| 62\~74 | <b>property-based API.</b> ① `QMessageBox(self)`로 객체를 만들고 ② `set…()` 함수로 제목, 메시지, 보조 메시지, 자세한 정보, 아이콘, 버튼, 기본 버튼, Esc 버튼을 하나씩 정한 뒤 ③ `exec_()`로 띄운다. static function으로는 넣을 수 없는 InformativeText와 DetailedText를 쓸 수 있다. `'\n'`은 줄 바꿈이다. |
| 76\~83 | 같은 코드가 네 번 반복되지 않도록, 아이콘·제목·메시지·버튼을 받아 메시지 박스를 띄우고 결과를 돌려주는 함수를 만들었다. |
| 85\~104 | 이 함수로 static function과 같은 모양의 메시지 박스 네 개를 만든다. |
| 112\~114 | <b>사용자 버튼.</b> `addButton('글자', 역할)`은 만들어진 버튼 객체를 돌려주므로 변수에 저장해 둔다. `addButton(QMessageBox.Abort)`처럼 Standard Button도 추가할 수 있다. 버튼이 놓이는 순서는 추가한 순서가 아니라 <b>역할(Role)</b>에 따라 정해진다. |
| 115\~123 | 사용자 버튼은 Standard Button이 아니므로 `exec_()`의 리턴 값 대신 `clickedButton()`으로 눌린 버튼 객체를 받아, 저장해 둔 버튼과 비교한다. |
| 124 | `buttonRole()`로 그 버튼의 역할을 알아낸다. |

## 24.6 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex43_messagebox.png" width="299" alt="메인 창"><br><sub>메인 창</sub></td>
<td align="center" valign="bottom"><img src="../images/ex43_messagebox_prop.png" width="281" alt="property-based API 버튼"><br><sub>property-based API 버튼</sub></td>
<td align="center" valign="bottom"><img src="../images/ex43_messagebox_user.png" width="204" alt="사용자 버튼 추가"><br><sub>사용자 버튼 추가</sub></td>
</tr>
</table>

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex43_messagebox_crit.png" width="200" alt="critical"><br><sub>critical</sub></td>
<td align="center" valign="bottom"><img src="../images/ex43_messagebox_info.png" width="149" alt="information"><br><sub>information</sub></td>
<td align="center" valign="bottom"><img src="../images/ex43_messagebox_ques.png" width="188" alt="question"><br><sub>question</sub></td>
<td align="center" valign="bottom"><img src="../images/ex43_messagebox_warn.png" width="200" alt="warning"><br><sub>warning</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
# static function 쪽 : critical(Retry 선택), information, question(Yes 선택), warning(Cancel 선택)
Retry 를 눌렀습니다
information : True
Yes 를 눌렀습니다
warning : False
# property-based API 버튼 → Save 선택
Save : True
Retry : False
Yes : True
Ok : True
# 사용자 버튼 추가 → User OK 선택
User OK 를 눌렀습니다
AcceptRole 인가 : True
```

- 사용자 버튼은 User Cancel → Abort → User OK 순서로 추가했지만 화면에는 User OK가 맨 앞에 놓였다. 역할에 따라 운영체제의 관례대로 정렬되기 때문이며, 순서는 운영체제마다 다르다.
- property-based API의 'Show Details…' 버튼은 `setDetailedText()`를 부르면 자동으로 생긴다.

## 24.7 실습 — 로그인 창

다음 프로그램을 작성합니다. 16장의 InputMask·Validator 예제를 활용합니다.

- 아이디: AXQ1000 \~ AXQ1004, 비밀번호 숫자 6자리: 초기 123456
- <b>확인</b> 버튼 누를 때 동작:
  - 아이디/비밀번호 항목이 invalid → "아이디/비밀번호를 입력해 주세요" critical 메시지
  - 없는 아이디일 경우 → "존재하지 않는 아이디 입니다" warning 메시지
  - 비밀번호가 틀릴 경우 → "비밀번호가 틀렸습니다." warning 메시지
  - 비밀번호가 일치할 경우 → "인증되었습니다" information 메시지
- <b>변경</b> 버튼 누를 때 동작:
  - 아이디/비밀번호 항목이 invalid → "아이디/비밀번호를 입력해 주세요" critical 메시지
  - 비밀번호 변경 클릭 시 → "비밀번호를 변경하시겠습니까?" Yes/No question 메시지
  - YES 클릭 시 → "비밀번호 변경 : [변경된 비밀번호]" information 메시지

아래는 이 조건에 맞춰 작성한 예시 답안입니다. 먼저 스스로 만들어 본 뒤 비교해 보세요.

🖼️ <b>화면 구성 — ex44_login / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 260 × 130 · windowTitle: <b>Login</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;formLayout | 폼 Layout |   |
| │&nbsp;└&nbsp;label | QLabel | 0행 0열 · text: <b>아이디</b> |
| │&nbsp;└&nbsp;linID | QLineEdit | 0행 1열 |
| │&nbsp;└&nbsp;label_2 | QLabel | 1행 0열 · text: <b>비밀번호</b> |
| │&nbsp;└&nbsp;linPW | QLineEdit | 1행 1열 |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;btnChange | QPushButton | text: <b>변경</b> |
| │&nbsp;└&nbsp;horizontalSpacer | Spacer | Horizontal |
| │&nbsp;└&nbsp;btnOK | QPushButton | text: <b>확인</b> |

📄 <b>[ex44_login / Main.py](../examples/ex44_login/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtCore import QRegExp
from PyQt5.QtGui import QRegExpValidator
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

        # 아이디 5개, 처음 비밀번호는 모두 123456
        self.users = {}
        for no in range(1000, 1005):
            self.users['AXQ' + str(no)] = '123456'

        self.linID.setInputMask('>AAA9999')                       # 16.5절
        self.linPW.setValidator(QRegExpValidator(QRegExp('[0-9]{6}'), self))
        self.linPW.setEchoMode(QLineEdit.Password)

        self.btnOK.clicked.connect(self.btnOK_clicked)
        self.btnChange.clicked.connect(self.btnChange_clicked)

    def check_input(self):
        # 두 칸이 모두 형식에 맞으면 True
        if self.linID.hasAcceptableInput() and self.linPW.hasAcceptableInput():
            return True
        QMessageBox.critical(self, 'Login', '아이디/비밀번호를 입력해 주세요')
        return False

    def btnOK_clicked(self):
        if not self.check_input():
            return
        user_id = self.linID.text()
        password = self.linPW.text()

        if user_id not in self.users:
            QMessageBox.warning(self, 'Login', '존재하지 않는 아이디 입니다')
        elif self.users[user_id] != password:
            QMessageBox.warning(self, 'Login', '비밀번호가 틀렸습니다.')
        else:
            QMessageBox.information(self, 'Login', '인증되었습니다')

    def btnChange_clicked(self):
        if not self.check_input():
            return
        user_id = self.linID.text()
        password = self.linPW.text()

        if user_id not in self.users:
            QMessageBox.warning(self, 'Login', '존재하지 않는 아이디 입니다')
            return

        r = QMessageBox.question(self, 'Login', '비밀번호를 변경하시겠습니까?',
                                 QMessageBox.Yes | QMessageBox.No)
        if r == QMessageBox.Yes:
            self.users[user_id] = password
            QMessageBox.information(self, 'Login', '비밀번호 변경 : ' + password)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 22\~24 | 아이디와 비밀번호를 <b>딕셔너리</b>에 넣어 둔다. 딕셔너리는 `{'AXQ1000': '123456', …}`처럼 '이름: 값' 쌍을 모아 둔 것으로, `self.users['AXQ1000']`이라고 쓰면 그 아이디의 비밀번호가 나온다. `range(1000, 1005)`는 1000부터 1004까지이다. |
| 26\~28 | 아이디는 InputMask로 '대문자 3개 + 숫자 4개', 비밀번호는 Validator로 '숫자 6개'만 받는다(16장). |
| 33\~38 | 두 버튼이 똑같이 하는 입력 검사를 함수 하나로 만들었다. 형식에 맞으면 True, 아니면 critical 메시지를 띄우고 False를 돌려준다. |
| 41\~42 | 검사에 실패하면 `return`으로 슬롯을 끝낸다. |
| 46\~51 | `아이디 not in self.users`는 딕셔너리에 그 아이디가 없으면 True이다. 없는 아이디 → 틀린 비밀번호 → 일치의 순서로 확인한다. |
| 63\~67 | question 메시지의 답이 Yes일 때만 딕셔너리의 비밀번호를 지금 입력된 값으로 바꾸고 알려 준다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex44_login.png" width="260" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex44_login_b.png" width="260" alt="AXQ1000과 비밀번호를 입력한 화면"><br><sub>AXQ1000과 비밀번호를 입력한 화면</sub></td>
</tr>
</table>

아래는 차례로 입력하고 버튼을 눌렀을 때 뜬 메시지 박스의 종류와 내용입니다.

<b>실행 결과 (터미널 출력)</b>

```text
# 아무것도 입력하지 않고 확인
[critical] 아이디/비밀번호를 입력해 주세요
# AXQ2000 / 123456 → 확인
[warning] 존재하지 않는 아이디 입니다
# AXQ1000 / 111111 → 확인
[warning] 비밀번호가 틀렸습니다.
# AXQ1000 / 123456 → 확인
[information] 인증되었습니다
# AXQ1000 / 654321 → 변경 (Yes 선택)
[question] 비밀번호를 변경하시겠습니까?
[information] 비밀번호 변경 : 654321
# AXQ1000 / 123456 → 확인 (바뀌기 전 비밀번호)
[warning] 비밀번호가 틀렸습니다.
# AXQ1000 / 654321 → 확인
[information] 인증되었습니다
```

변경한 비밀번호는 프로그램을 끄면 사라지고 다시 123456이 됩니다. 계속 남기려면 파일에 저장해야 합니다.

## 24.8 ⑥ 자주 하는 실수

#### ❌ ① 첫 번째 인자(parent)를 빠뜨린다

`QMessageBox.information('알림', '저장했습니다.')`처럼 부모를 빼면 제목 문자열이 부모 자리에 들어가 `TypeError`가 납니다. 첫 인자는 항상 `self`(부모가 없으면 `None`)입니다.

#### ❌ ② 누른 버튼을 글자와 비교한다

`if r == 'Yes':`는 항상 거짓입니다. 돌려받는 값은 글자가 아니라 `QMessageBox.Yes` 같은 상수입니다.

#### ❌ ③ 객체를 만들고 exec\_()를 부르지 않는다

property-based API에서는 속성을 정하는 것만으로는 창이 뜨지 않습니다. 마지막에 `msg.exec_()`를 불러야 합니다.

#### ❌ ④ 버튼 여러 개를 쉼표로 나열한다

`QMessageBox.Yes, QMessageBox.No`라고 쓰면 No는 '기본 버튼' 자리에 들어가 Yes 버튼 하나만 나옵니다. 여러 버튼은 `QMessageBox.Yes | QMessageBox.No`처럼 `|`로 묶습니다.

#### ❌ ⑤ 사용자 버튼을 exec\_()의 리턴 값으로 구분하려고 한다

`addButton('글자', 역할)`로 만든 버튼은 Standard Button이 아닙니다. `clickedButton()`이 돌려주는 버튼 객체를 저장해 둔 변수와 비교합니다.

> <b>📌 24장 핵심 정리</b>
>
> - 간단한 알림과 질문은 static function: `r = QMessageBox.question(self, 제목, 메시지, 버튼들, 기본 버튼)`.
> - 아이콘에 따라 `information`, `question`, `warning`, `critical`을 고른다.
> - 누른 버튼은 `r == QMessageBox.Yes`처럼 상수와 비교한다.
> - 보조 메시지나 사용자 버튼이 필요하면 객체를 만들어 속성을 정하고 `exec_()`로 띄운다.

===================================================== CH 25

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 23장](ch23_qfiledialog.md) &nbsp;|&nbsp; [25장 →](ch25_qdialog.md)
