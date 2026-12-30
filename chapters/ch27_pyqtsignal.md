[📚 목차](../README.md) &nbsp;|&nbsp; [← 26장](ch26_dialog-data.md) &nbsp;|&nbsp; [28장 →](ch28_event-handler.md)

# 27장 사용자 정의 시그널 — pyqtSignal

> <b>🎯 이 장에서 배우는 것</b>
>
> - 내가 원하는 시그널을 직접 만드는 방법
> - emit()으로 시그널을 발생시키고 값을 함께 보내는 방법
> - 26장의 예제를 사용자 정의 시그널로 다시 만들기

## 27.1 ① 역할과 사용 목적

지금까지는 Widget이 미리 가지고 있는 시그널(`clicked`, `valueChanged`, `accepted` …)만 썼습니다. 시그널은 직접 만들 수도 있습니다. 26장에서는 Main Window가 Dialog에게 "값을 달라"고 `getInfo()`를 불렀지만, 사용자 정의 시그널을 쓰면 반대로 <b>Dialog가 "값이 준비됐다"고 알리면서 값을 함께 보낼</b> 수 있습니다. Main Window는 그 시그널에 슬롯만 연결해 두면 됩니다.

## 27.2 ② 만드는 법과 쓰는 법

### 사용자 시그널 정의

- `QtCore.pyqtSignal([type])` → 사용자가 임의의 시그널을 정의하기 위한 클래스
  - type: 시그널 발생 시 슬롯에 전달할 인자의 type (str, tuple, list …)
- `user_signal = pyqtSignal(tuple)`
  - 시그널 발생 시 tuple을 슬롯에 전달하는 user_signal이란 이름의 시그널이 생성됨
- <b>pyqtSignal 객체는 반드시 클래스 변수로 생성해야 함</b>

### 사용자 시그널 발생

- `signal이름.emit(*args)` → 정의된 시그널을 발생시키는 메서드
  - args: 시그널 발생 시 슬롯에 전달할 인자
- `user_signal.emit((1, 2, 3))`
  - user_signal이 슬롯 호출 시 tuple (1, 2, 3)을 argument로 전달하며 호출

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>클래스 변수</b>: `class` 줄 바로 아래, 함수(`def`) 바깥에 만든 변수. `__init__` 안에서 `self.이름 = …`으로 만드는 instance 변수와 위치가 다르다.
> - <b>emit</b>: '내보내다'. 시그널을 발생시킨다는 뜻이다.

| 단계 | 코드 | 어디에 쓰나 |
|---|---|---|
| ① 정의 | `user_signal = pyqtSignal(tuple)` | 시그널을 내보낼 클래스의 `class` 줄 바로 아래 |
| ② 연결 | `dlg.user_signal.connect(self.print_info)` | 시그널을 받을 쪽 (객체를 만든 뒤) |
| ③ 발생 | `self.user_signal.emit(값)` | 시그널을 내보낼 클래스의 함수 안 |

정의할 때 괄호 안에 쓴 type과, `emit()`에 넣는 값, 슬롯이 받는 인자가 서로 맞아야 합니다. `pyqtSignal()`처럼 비우면 값을 전달하지 않는 시그널이고, `pyqtSignal(str, int)`처럼 두 개를 쓰면 `emit('a', 1)`로 두 값을 보냅니다.

## 27.3 ③ 코드 예제

"[예제3] 다음 프로그램을 분석하고 사용자 정의 signal을 이해하라." 26장의 예제를 사용자 정의 signal을 이용해서 다시 작성한 예입니다. 화면(`main_wnd.ui`, `dialog.ui`)은 26장과 같습니다.

📄 <b>[ex47_user_signal / Main.py](../examples/ex47_user_signal/Main.py)</b>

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
from PyQt5.QtCore import Qt, pyqtSignal


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.actionHobby.triggered.connect(self.show_dialog)

    def show_dialog(self):
        dlg = dlgForm(self, name=self.editName.text())

        # 발생한 user_signal 을 print_info 슬롯에 연결
        dlg.user_signal.connect(self.print_info)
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
    # 사용자 정의 시그널 : 반드시 클래스 변수로 만든다
    user_signal = pyqtSignal(tuple)

    def __init__(self, parent=None, flag=Qt.Dialog, name=None):
        super().__init__(parent, flag)
        self.setupUi(self)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.reject)
        self.buttonBox.clicked.connect(self.btn_clicked)
        self.editNick.setText(name)

    def btn_clicked(self, btn):
        # 눌린 버튼이 OK 버튼이면 user_signal 발생
        if btn == self.buttonBox.button(QDialogButtonBox.Ok):
            self.user_signal.emit(self.getInfo())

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

## 27.4 ④ 코드 해설

26장과 달라진 곳만 봅니다.

| 줄 | 설명 |
|---|---|
| 20 | `pyqtSignal`을 `PyQt5.QtCore`에서 import한다. |
| 33 | <b>② 연결.</b> Dialog의 `user_signal`을 `print_info` 슬롯에 연결한다. 26장의 `lambda`가 없어졌다. 시그널이 값(tuple)을 직접 실어 오기 때문이다. |
| 36 | 슬롯 `print_info(self, tinfo)`는 시그널이 전달한 tuple을 `tinfo`로 받는다. 내용은 26장과 같다. |
| 51 | <b>① 정의.</b> `class dlgForm` 줄 바로 아래, `__init__`보다 위에 쓴다(클래스 변수). |
| 58 | Button Box의 `clicked(버튼)` 시그널은 안의 어느 버튼을 누르든 발생하고, 눌린 버튼 객체를 전달한다. |
| 61\~64 | <b>③ 발생.</b> `self.buttonBox.button(QDialogButtonBox.Ok)`는 Button Box 안의 OK 버튼 객체이다. 눌린 버튼이 OK이면 `getInfo()`의 결과를 실어 `user_signal`을 내보낸다. |

<p align="center">
<img src="../images/fig06.png" width="756" alt="사용자 정의 시그널의 흐름. Dialog는 누가 받는지 몰라도 시그널만 내보내면 된다.">
<br><sub>사용자 정의 시그널의 흐름. Dialog는 누가 받는지 몰라도 시그널만 내보내면 된다.</sub>
</p>

## 27.5 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex47_user_signal_dlg.png" width="240" alt="Dialog에서 취미 두 개를 고르고 OK"><br><sub>Dialog에서 취미 두 개를 고르고 OK</sub></td>
<td align="center" valign="bottom"><img src="../images/ex47_user_signal_b.png" width="260" alt="Main Window에 표시된 결과"><br><sub>Main Window에 표시된 결과</sub></td>
</tr>
</table>

화면과 동작은 26장과 똑같습니다. 달라진 것은 값이 전달되는 방식뿐입니다.

|   | 26장 (get 메서드) | 27장 (사용자 정의 시그널) |
|---|---|---|
| <b>값을 얻는 쪽</b> | Main Window가 `dlg.getInfo()`를 <b>불러서 가져온다</b> | Dialog가 `emit(값)`으로 <b>보내 준다</b> |
| <b>연결</b> | `dlg.accepted.connect(lambda: …)` | `dlg.user_signal.connect(self.print_info)` |
| <b>알맞은 경우</b> | 닫힐 때 한 번만 값을 받으면 될 때 | Dialog를 닫지 않고도 여러 번 값을 보내야 할 때(예: '적용' 버튼), 받는 곳이 여러 군데일 때 |

## 27.6 ⑥ 자주 하는 실수

#### ❌ ① 시그널을 \_\_init\_\_ 안에서 self.user_signal = pyqtSignal(tuple)로 만든다

이렇게 만들면 `connect`할 때 `AttributeError: 'PyQt5.QtCore.pyqtSignal' object has no attribute 'connect'`가 납니다. 시그널은 <b>반드시 클래스 변수</b>로, `class` 줄 바로 아래에 만듭니다.

#### ❌ ② emit에 값을 풀어서 넣는다

`pyqtSignal(tuple)`은 tuple <b>하나</b>를 보내는 시그널입니다. `emit(1, 2, 3)`은 값 세 개를 보내려는 것이라 TypeError가 나고, `emit((1, 2, 3))`처럼 괄호를 한 번 더 써서 tuple 하나로 보내야 합니다.

#### ❌ ③ 슬롯이 값을 받지 않는다

값을 실어 보내는 시그널에 연결한 슬롯이 그 값을 쓰려면 `def print_info(self, tinfo):`처럼 받을 인자가 있어야 합니다.

#### ❌ ④ 객체를 만들기 전에 연결하려고 한다

`dlgForm.user_signal.connect(…)`처럼 클래스 이름으로는 연결할 수 없습니다. `dlg = dlgForm(…)`으로 객체를 만든 다음 `dlg.user_signal.connect(…)`로 연결합니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - Dialog에 '적용' 버튼을 하나 더 놓고, 누르면 Dialog를 닫지 않은 채 `user_signal`만 내보내게 해 보세요. Main Window의 글자가 바로 바뀌나요?
> - `pyqtSignal(tuple)`을 `pyqtSignal(str, list, str)`로 바꾸고, `emit()`과 슬롯도 값 세 개를 주고받도록 고쳐 보세요.

> <b>📌 27장 핵심 정리</b>
>
> - 시그널은 `이름 = pyqtSignal(전달할 type)`으로 직접 만들 수 있다. 반드시 클래스 변수로 만든다.
> - `self.이름.emit(값)`으로 발생시키고, 받는 쪽은 `객체.이름.connect(슬롯)`으로 연결한다.
> - 값을 가진 쪽이 필요한 때에 값을 보내 줄 수 있어, 창과 창 사이에 데이터를 넘길 때 편리하다.

===================================================== CH 28

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 26장](ch26_dialog-data.md) &nbsp;|&nbsp; [28장 →](ch28_event-handler.md)
