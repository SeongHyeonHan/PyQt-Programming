[📚 목차](../README.md) &nbsp;|&nbsp; [← 25장](ch25_qdialog.md) &nbsp;|&nbsp; [27장 →](ch27_pyqtsignal.md)

# 26장 Dialog와 데이터 주고받기

> <b>🎯 이 장에서 배우는 것</b>
>
> - Main Window의 값을 Dialog에 넘겨주는 방법
> - Dialog에서 입력한 값을 Main Window로 가져오는 방법
> - lambda로 슬롯에 값을 넘기는 방법

## 26.1 ① 데이터를 주고받는 방법

Dialog는 보통 무언가를 입력받으려고 띄웁니다. 그러려면 두 방향의 전달이 필요합니다.

### Dialog에 정보를 넘겨줄 경우

- Dialog 클래스 `__init__` 함수의 argument에 인자로 넘겨준다.
  - `dlg = dlgForm(self, name='아무개')` 형태로 생성자에 넘겨주며 객체 생성
- `def __init__(self, parent=None, flag=Qt.Dialog, name=None, …)`
  - 넘겨받은 name parameter를 활용. 예) Dialog의 LineEdit에 기입
  - 더 필요한 정보가 있는 경우 parameter를 더 생성

### Dialog로부터 정보를 받을 경우

- 방법 1 — Instance 변수를 생성하여 dialog에서 직접 접근
  - Form에 instance 변수 생성 → dialog에서 `self.parent().변수명 = 값`
- 방법 2 — dialog에 `get…()` 메서드를 작성하고 main window에서 호출하여 값을 획득
  - main window에서 필요로 하는 정보를 리턴하는 메서드들 작성
  - main window에서 메서드를 호출해서 사용

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>생성자</b>: 객체를 만들 때 자동으로 실행되는 `__init__` 함수. `dlgForm(…)`의 괄호 안에 쓴 값이 `__init__`의 인자로 들어간다.
> - <b>instance 변수</b>: `self.이름`으로 만든, 객체가 가지고 있는 변수.
> - <b>리턴(return)</b>: 함수가 자신을 부른 곳으로 값을 돌려주는 것.

이 장의 예제는 방법 2를 씁니다. Dialog가 "내 안의 값은 이 함수로 물어보라"고 창구를 만들어 두는 방식이라, Main Window가 Dialog 안의 Widget 이름을 몰라도 됩니다.

## 26.2 ③ 코드 예제

"[예제2] 다음 프로그램을 작성하며 데이터 교환을 이해하라."

- main window에 입력된 이름이 dialog의 line edit에 표시
  - dialog 생성 시 인자로 전달
  - dlg 객체 생성 후 signal과 slot 연결 → 실제 데이터를 표시하는 `print_info` 함수 작성
- dialog에서 선택된 성별, 취미, 변경된 닉네임이 main window에 표시
  - `getNick`, `getHobby`, `getGender` 및 모든 정보를 획득하는 `getInfo` 메서드 작성
- 닉네임이 없으면 '없음' 표시, 취미 선택이 없으면 '없음' 표시

Main Window의 메뉴 <b>Personal &gt; Hobby</b>를 선택하면 Dialog가 뜹니다(20장). Dialog의 아래쪽에는 위젯 상자의 <b>Dialog Button Box</b>(QDialogButtonBox)를 놓았습니다. OK와 Cancel 버튼이 들어 있는 Widget으로, OK를 누르면 `accepted`, Cancel을 누르면 `rejected` 시그널이 발생합니다.

🖼️ <b>화면 구성 — ex46_dialog_data / main_wnd.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 260 × 170 · windowTitle: <b>MainWindow</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;label | QLabel | text: <b>이름 :</b> |
| │&nbsp;└&nbsp;editName | QLineEdit | placeholderText: 이름입력 |
| └&nbsp;lblNick | QLabel | text: <b>닉네임 표시</b> |
| └&nbsp;lblGender | QLabel | text: <b>성별표시</b> |
| └&nbsp;lblHobby | QLabel | text: <b>취미표시</b> |
| └&nbsp;verticalSpacer | Spacer | Vertical |
| <b>menubar</b> | QMenuBar | 메뉴 바 (Main Window에 처음부터 있다) |
| └&nbsp;menuPersonal | QMenu | title: <b>Personal</b> |
| │&nbsp;└&nbsp;actionHobby | QAction | text: <b>Hobby</b> |

🖼️ <b>화면 구성 — ex46_dialog_data / dialog.ui</b> (Designer에서 만드는 화면 — Dialog (새 폼 → Dialog without Buttons))

창 크기 240 × 280 · windowTitle: <b>Dialog</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;label | QLabel | text: <b>닉네임</b> |
| │&nbsp;└&nbsp;editNick | QLineEdit |   |
| └&nbsp;groupGender | QGroupBox | title: <b>성별</b> |
| │&nbsp;└&nbsp;horizontalLayout_2 | 수평 Layout |   |
| │&nbsp;│&nbsp;└&nbsp;rdoMale | QRadioButton | text: <b>남성</b> · checked: true |
| │&nbsp;│&nbsp;└&nbsp;rdoFemale | QRadioButton | text: <b>여성</b> |
| └&nbsp;groupHobby | QGroupBox | title: <b>취미</b> |
| │&nbsp;└&nbsp;verticalLayout_2 | 수직 Layout |   |
| │&nbsp;│&nbsp;└&nbsp;checkBox | QCheckBox | text: <b>낚시</b> |
| │&nbsp;│&nbsp;└&nbsp;checkBox_2 | QCheckBox | text: <b>서핑</b> |
| │&nbsp;│&nbsp;└&nbsp;checkBox_3 | QCheckBox | text: <b>여행</b> |
| └&nbsp;buttonBox | QDialogButtonBox | orientation: Horizontal · standardButtons: Cancel\|Ok |

📄 <b>[ex46_dialog_data / Main.py](../examples/ex46_dialog_data/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtWidgets import *

MAIN_FILE_NAME = 'main_wnd'
DIALOG_FILE_NAME = 'dialog'
subprocess.run([
    sys.executable,
    '-m', 'PyQt5.uic.pyuic',
    '-x', f'{MAIN_FILE_NAME}.ui',
    '-o', f'{MAIN_FILE_NAME}.py'
])
subprocess.run([
    sys.executable,
    '-m', 'PyQt5.uic.pyuic',
    '-x', f'{DIALOG_FILE_NAME}.ui',
    '-o', f'{DIALOG_FILE_NAME}.py'
])
from main_wnd import Ui_MainWindow
from dialog import Ui_Dialog
from PyQt5.QtCore import Qt


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.actionHobby.triggered.connect(self.show_dialog)

    def show_dialog(self):
        # dlgForm 객체를 만들면서 이름을 넘겨준다
        dlg = dlgForm(self, name=self.editName.text())

        dlg.accepted.connect(lambda: self.print_info(dlg.getInfo()))
        dlg.open()

    def print_info(self, tinfo):
        # 다이얼로그에서 넘겨받은 tinfo 를 main window 에 표시
        nick = tinfo[0]
        hobby = ','.join(tinfo[1])
        if nick == '':
            nick = '없음'
        if hobby == '':
            hobby = '없음'
        self.lblNick.setText('닉네임 : ' + nick)
        self.lblHobby.setText('취미 : ' + hobby)
        self.lblGender.setText('성별 : ' + tinfo[2])


class dlgForm(QDialog, Ui_Dialog):
    def __init__(self, parent=None, flag=Qt.Dialog, name=None):
        super().__init__(parent, flag)
        self.setupUi(self)
        self.buttonBox.accepted.connect(self.accept)     # OK
        self.buttonBox.rejected.connect(self.reject)     # Cancel
        # 넘어온 name 을 line edit 에 표시
        self.editNick.setText(name)

    def getNick(self):
        # 닉네임 리턴
        return self.editNick.text()

    def getHobby(self):
        # 선택된 취미를 list 로 만들어 리턴
        lst_hobby = [chklist.text()
                     for chklist in self.groupHobby.findChildren(QCheckBox)
                     if chklist.isChecked()]
        return lst_hobby

    def getGender(self):
        # 선택된 성별을 문자열로 리턴
        if self.rdoFemale.isChecked():
            gender = '여자'
        elif self.rdoMale.isChecked():
            gender = '남자'
        else:
            gender = '모름'
        return gender

    def getInfo(self):
        r = self.getNick(), self.getHobby(), self.getGender()
        return r


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 26.3 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 27 | 메뉴 항목(action)의 `triggered`에 Dialog를 띄우는 슬롯을 연결한다. |
| 31 | <b>Main Window → Dialog.</b> Dialog 객체를 만들면서 입력 칸의 이름을 `name=`으로 넘긴다. `name=값`처럼 인자의 이름을 적어 주면, 그 앞의 `flag`를 건너뛰고 원하는 인자에만 값을 줄 수 있다. |
| 33 | <b>Dialog → Main Window.</b> OK를 눌러 accepted가 발생하면 `dlg.getInfo()`로 값을 받아 `print_info`에 넘긴다. `lambda`는 아래 '더 알아보기' 참고. |
| 34 | `open()`으로 띄운다. 바로 돌아오므로 결과는 33번째 줄의 연결을 통해 받는다(25장). |
| 36\~46 | `tinfo`는 (닉네임, 취미 리스트, 성별) tuple이다. `','.join(리스트)`는 리스트의 글자들을 쉼표로 이어 한 문자열로 만든다. 빈 문자열이면 '없음'으로 바꾼다. |
| 50 | Dialog의 `__init__`에 `name=None` 인자를 추가했다. |
| 53\~54 | Button Box의 `accepted`, `rejected`를 Dialog의 `accept`, `reject`에 연결한다. OK → Dialog의 accepted, Cancel → rejected로 이어진다. |
| 56 | 넘겨받은 name을 닉네임 입력 칸에 표시한다. |
| 58\~60 | 닉네임을 돌려주는 메서드. |
| 62\~67 | 취미 Group Box 안의 체크 박스 가운데 체크된 것의 글자만 모아 리스트로 돌려준다(11장 11.7절). |
| 69\~77 | 선택된 라디오 버튼에 따라 '여자', '남자'를 돌려준다. 화면의 글자(남성/여성)와 다른 값을 돌려줄 수 있다는 점이 메서드로 만드는 방식의 장점이다. |
| 79\~81 | 세 값을 한꺼번에 돌려준다. 값을 쉼표로 나열하면 tuple이 된다. |

> [!TIP]
> <b>더 알아보기 — lambda</b>
>
> `connect()`의 괄호 안에는 <b>함수 이름</b>을 써야 합니다. `dlg.accepted.connect(self.print_info(dlg.getInfo()))`라고 쓰면 연결하는 그 순간에 함수가 실행되어 버립니다(4장의 '괄호를 붙이는 실수').
>
> `lambda: 식`은 <b>이름 없는 작은 함수</b>를 그 자리에서 만듭니다. `lambda: self.print_info(dlg.getInfo())`는 "불리면 `self.print_info(dlg.getInfo())`를 실행하는 함수"이므로, accepted가 발생했을 때에야 `getInfo()`가 실행됩니다. 아래와 같이 슬롯을 따로 만드는 것과 같은 일을 합니다.
>
> ```python
>         self.dlg = dlgForm(self, name=self.editName.text())
>         self.dlg.accepted.connect(self.dlg_accepted)
>
>     def dlg_accepted(self):
>         self.print_info(self.dlg.getInfo())
> ```

## 26.4 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex46_dialog_data_a.png" width="260" alt="① 이름을 입력하고 Personal → Hobby"><br><sub>① 이름을 입력하고 Personal → Hobby</sub></td>
<td align="center" valign="bottom"><img src="../images/ex46_dialog_data_dlg.png" width="240" alt="② 이름이 닉네임 칸에 들어 있다. 취미 두 개 체크"><br><sub>② 이름이 닉네임 칸에 들어 있다. 취미 두 개 체크</sub></td>
<td align="center" valign="bottom"><img src="../images/ex46_dialog_data_b.png" width="260" alt="③ OK를 누른 뒤"><br><sub>③ OK를 누른 뒤</sub></td>
</tr>
</table>

<p align="center">
<img src="../images/ex46_dialog_data_c.png" width="260" alt="이름을 비우고 여성만 고른 뒤 OK">
<br><sub>이름을 비우고 여성만 고른 뒤 OK</sub>
</p>

- Cancel을 누르면 accepted가 발생하지 않으므로 Main Window의 내용은 바뀌지 않는다.
- Dialog를 다시 열면 체크했던 취미가 남아 있지 않다. 열 때마다 `dlgForm(…)`으로 새 객체를 만들기 때문이다.

## 26.5 ⑥ 자주 하는 실수

#### ❌ ① TypeError: \_\_init\_\_() got an unexpected keyword argument 'name'

Dialog 클래스의 `__init__`에 `name=None`을 추가하지 않고 `dlgForm(self, name=…)`으로 부른 경우입니다. 넘기는 쪽과 받는 쪽의 인자 이름이 같아야 합니다.

#### ❌ ② dlgForm(self, self.editName.text())처럼 이름 없이 넘긴다

두 번째 자리는 `flag`이므로 문자열이 flag로 들어가 오류가 납니다. `name=`을 붙여 넘깁니다.

#### ❌ ③ connect 안에서 함수를 바로 실행한다

`dlg.accepted.connect(self.print_info(dlg.getInfo()))`는 Dialog를 띄우기도 전에 `getInfo()`를 실행하고, 그 결과(None)를 연결하려다 오류가 납니다. `lambda:`를 붙이거나 슬롯을 따로 만듭니다.

#### ❌ ④ open() 바로 다음 줄에서 dlg.getInfo()를 부른다

`open()`은 바로 돌아오므로 그때는 사용자가 아직 아무것도 고르지 않았습니다. `exec()`를 쓰면 닫힌 뒤에 돌아오므로 다음 줄에서 바로 읽을 수 있습니다: `if dlg.exec() == QDialog.Accepted: self.print_info(dlg.getInfo())`

> <b>📌 26장 핵심 정리</b>
>
> - Dialog에 값을 줄 때: `__init__`에 인자를 추가하고 `dlgForm(self, name=값)`으로 만든다.
> - Dialog에서 값을 받을 때: Dialog에 `get…()` 메서드를 만들고, accepted 시그널이 발생하면 Main Window에서 부른다.
> - 슬롯에 값을 넘겨야 하면 `lambda: 함수(값)`을 연결한다.

===================================================== CH 27

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 25장](ch25_qdialog.md) &nbsp;|&nbsp; [27장 →](ch27_pyqtsignal.md)
