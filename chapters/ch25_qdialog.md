[📚 목차](../README.md) &nbsp;|&nbsp; [← 24장](ch24_qmessagebox.md) &nbsp;|&nbsp; [26장 →](ch26_dialog-data.md)

# 25장 QDialog — 내가 만드는 Dialog

> <b>🎯 이 장에서 배우는 것</b>
>
> - Designer에서 Dialog 화면을 만들고 Main Window에서 띄우는 방법
> - 창이 두 개일 때의 Main.py 구조
> - Dialog를 닫는 accept(), reject(), done()과 그때 발생하는 시그널
> - Dialog를 여는 exec(), open(), show()의 차이

## 25.1 ① 역할과 사용 목적

QDialog는 <b>Dialog window의 base가 되는 class</b>입니다. 23장과 24장의 표준 Dialog로 충분하지 않을 때, 예를 들어 여러 항목을 한꺼번에 입력받는 '설정' 창이 필요할 때 QDialog를 물려받아 직접 만듭니다.

Designer의 새 폼 창에는 Dialog용 템플릿이 세 가지 있습니다.

| 템플릿 | 모양 |
|---|---|
| <b>Dialog with Buttons Bottom</b> | 아래쪽에 확인/취소 버튼이 놓인 Dialog |
| <b>Dialog with Buttons Right</b> | 오른쪽에 확인/취소 버튼이 놓인 Dialog |
| <b>Dialog without Buttons</b> | 버튼이 없는 빈 Dialog |

Main Window와 달리 Dialog에는 메뉴 바, 툴 바, 상태 바, centralwidget이 없고, Widget을 폼 위에 바로 놓습니다.

## 25.2 ② 주요 함수와 시그널

| 메서드 | 내용 |
|---|---|
| <b>setModal(bool)</b> | `show()` 호출 시 dialog를 modal로 표시할지 여부. `setWindowModality(Qt.ApplicationModal)`과 동일 |
| <b>setWindowModality(int)</b> | setModal보다 더 세밀한 모달리티 제어를 제공<br>· `Qt.ApplicationModal`: 모든 윈도우의 입력을 막음<br>· `Qt.WindowModal`: 직계 부모 윈도우의 입력만 막음<br>· `Qt.NonModal`: 다른 윈도우의 입력을 막지 않음(modeless) — 처음 값 |
| <b>setResult(int)</b> | dialog에서 리턴되는 code 지정. `QDialog.Accepted`나 `QDialog.Rejected`를 권고함 |
| <b>`result()`</b> | 지금 저장되어 있는 result code를 돌려준다 |

### 슬롯 — Dialog를 닫기와 열기

<table>
<tr><th>구분</th><th>슬롯</th><th>내용</th></tr>
<tr><td rowspan="3">dialog 닫기</td><td><b>accept()</b></td><td>dialog를 닫고 result code를 Accepted로 설정</td></tr>
<tr><td><b>reject()</b></td><td>dialog를 닫고 result code를 Rejected로 설정</td></tr>
<tr><td><b>done(int r)</b></td><td>dialog를 닫고 result code를 r로 설정</td></tr>
<tr><td rowspan="3">dialog 열기</td><td><b>exec()</b></td><td>dialog를 modal로 표시, DialogCode를 리턴 → <b>가장 일반적</b><br>DialogCode: <code>QDialog.Accepted</code> / <code>QDialog.Rejected</code></td></tr>
<tr><td><b>open()</b></td><td>window modal dialog를 표시함 → 즉시 리턴</td></tr>
<tr><td><b>show()</b></td><td>widget과 그 child widget을 나타냄 → 즉시 리턴</td></tr>
</table>

| 여는 함수 | 모달 방식 | 부른 줄 다음의 코드는 언제 실행되나 |
|---|---|---|
| <b>exec()</b> | Qt.ApplicationModal | dialog가 <b>닫힌 뒤</b> |
| <b>open()</b> | Qt.WindowModal | dialog가 뜨자마자 <b>바로</b> |
| <b>show()</b> | Qt.NonModal (바꾸지 않았을 때) | dialog가 뜨자마자 <b>바로</b> |

PyQt5에서는 `exec()`와 `exec_()` 둘 다 쓸 수 있습니다(2장 2.6절).

### 시그널

| 시그널 | 내용 |
|---|---|
| <b>accepted()</b> | `accept()` 호출 또는 `done()` 호출 시 인자가 Accepted일 경우 발생 |
| <b>rejected()</b> | `reject()` 호출 또는 `done()` 호출 시 인자가 Rejected일 경우 발생 |
| <b>finished()</b> | `done()`, `accept()`, `reject()`를 호출하여 result code가 설정되면 발생. result code를 전달한다 |

> [!TIP]
> <b>더 알아보기 — Accepted와 Rejected는 숫자입니다</b>
>
> 인자 `QDialog.Accepted`는 정수 1, `QDialog.Rejected`는 정수 0입니다. 즉 `done()`으로 dialog가 닫힐 때 `done(1)`은 accepted와 finished가, `done(0)`은 rejected와 finished가 발생하고, 1과 0 이외의 숫자가 올 경우에는 <b>finished()만</b> 발생합니다(실행해서 확인).

## 25.3 ③ 사용법 — 창이 두 개인 프로그램

Dialog를 직접 만들면 화면 파일이 두 개가 됩니다. Main Window용과 Dialog용을 따로 만들어 같은 폴더에 저장합니다.

```text
ex45_dialog_modal/
 ├─ Main.py
 ├─ main_wnd.ui      ← 새 폼 → Main Window 로 만든 화면
 └─ dialog.ui        ← 새 폼 → Dialog without Buttons 로 만든 화면
```

Main.py의 앞부분은 3장 3.7절의 틀에서 <b>변환을 두 번</b> 하도록 늘린 것입니다.

📄 <b>[ex45_dialog_modal / Main.py](../examples/ex45_dialog_modal/Main.py)</b> (1~20번째 줄)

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
```

| 줄 | 설명 |
|---|---|
| 4\~5 | 화면 파일이 두 개이므로 이름도 두 개를 정한다. |
| 6\~17 | `main_wnd.ui → main_wnd.py`, `dialog.ui → dialog.py`로 각각 변환한다. |
| 18 | Main Window의 UI 클래스. 폼의 objectName이 `MainWindow`이므로 `Ui_MainWindow`이다. |
| 19 | Dialog의 UI 클래스. Dialog 템플릿으로 만든 폼은 objectName이 `Dialog`이므로 클래스 이름이 `Ui_Dialog`가 된다. |
| 20 | 모달 방식 값(`Qt.NonModal` 등)에 쓰는 `Qt`를 import한다. |

클래스도 두 개를 만듭니다. Main Window는 지금까지와 같고, Dialog는 `QDialog`와 `Ui_Dialog`를 물려받습니다.

```python
class dlgForm(QDialog, Ui_Dialog):
    def __init__(self, parent=None, flag=Qt.Dialog):
        super().__init__(parent, flag)
        self.setupUi(self)
```

- `parent`: 이 Dialog의 부모 창. Main Window에서 `dlgForm(self)`로 만들면 Main Window가 부모가 된다. 부모를 주면 Dialog가 부모 창의 가운데에 뜨고, 항상 부모 창 위에 놓인다.
- `flag=Qt.Dialog`: 이 창이 Dialog 모양의 창이라는 표시. 그대로 둔다.
- `parent=None`처럼 `=값`이 붙은 인자는 <b>생략할 수 있는 인자</b>이고, 생략하면 그 값이 쓰인다.

## 25.4 ③ 코드 예제

"[예제1] 다음 프로그램을 분석하고 exec, open, show의 차이를 이해하라."

- Main Window: Progress Bar 하나와 `exec()`, `show()`, `open()` 버튼. 각 버튼은 그 방법으로 Dialog를 연 다음 Progress Bar를 0에서 100%까지 채운다.
- Dialog: `OK`, `Cancel` 버튼은 QDialog의 `accept`, `reject` 슬롯에 바로 연결하고, `accept()`, `reject()`, `done()` 버튼은 사용자 슬롯에서 그 함수를 부른다.

실행하면서 다음을 살펴봅니다.

- exec(), open(), show() 호출 시 Main Window의 progress bar 상태는?
- setWindowModality 변경 시 결과는?
- Dialog의 각 버튼 클릭 시 발생되는 시그널은?
- done()의 Dialog Code를 변경할 때 발생되는 시그널은?

🖼️ <b>화면 구성 — ex45_dialog_modal / main_wnd.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 110 · windowTitle: <b>Main Window</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;pBar | QProgressBar |   |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;btnExec | QPushButton | text: <b>exec()</b> |
| │&nbsp;└&nbsp;btnShow | QPushButton | text: <b>show()</b> |
| │&nbsp;└&nbsp;btnOpen | QPushButton | text: <b>open()</b> |

🖼️ <b>화면 구성 — ex45_dialog_modal / dialog.ui</b> (Designer에서 만드는 화면 — Dialog (새 폼 → Dialog without Buttons))

창 크기 300 × 110 · windowTitle: <b>Dialog</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;btnOk | QPushButton | text: <b>OK</b> |
| │&nbsp;└&nbsp;btnCancel | QPushButton | text: <b>Cancel</b> |
| │&nbsp;└&nbsp;horizontalSpacer | Spacer | Horizontal |
| └&nbsp;horizontalLayout_2 | 수평 Layout |   |
| │&nbsp;└&nbsp;btnAccept | QPushButton | text: <b>accept()</b> |
| │&nbsp;└&nbsp;btnReject | QPushButton | text: <b>reject()</b> |
| │&nbsp;└&nbsp;btnDone | QPushButton | text: <b>done()</b> |

📄 <b>[ex45_dialog_modal / Main.py](../examples/ex45_dialog_modal/Main.py)</b>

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
        self.btnExec.clicked.connect(self.exec_dialog)
        self.btnOpen.clicked.connect(self.open_dialog)
        self.btnShow.clicked.connect(self.show_dialog)

    def exec_dialog(self):
        print('********* exec clicked ********')
        dlg = dlgForm(self)
        dlg.accepted.connect(self.dlg_accept)
        dlg.rejected.connect(self.dlg_reject)
        dlg.finished.connect(self.dlg_finish)

        r = dlg.exec()
        print('exec return', r)
        self.run_progress()

    def open_dialog(self):
        print('********* open clicked ********')
        dlg = dlgForm(self)
        dlg.accepted.connect(self.dlg_accept)
        dlg.rejected.connect(self.dlg_reject)
        dlg.finished.connect(self.dlg_finish)

        r = dlg.open()
        print('open return', r)
        self.run_progress()

    def show_dialog(self):
        print('********* show clicked ********')
        dlg = dlgForm(self)

        dlg.setWindowModality(Qt.NonModal)
        # dlg.setWindowModality(Qt.WindowModal)
        # dlg.setWindowModality(Qt.ApplicationModal)

        dlg.accepted.connect(self.dlg_accept)
        dlg.rejected.connect(self.dlg_reject)
        dlg.finished.connect(self.dlg_finish)

        r = dlg.show()
        print('show return', r)
        self.run_progress()

    def run_progress(self):
        # 시간이 걸리는 작업을 흉내 낸다 : progress bar 를 0 에서 끝까지 채운다
        self.pBar.setRange(0, 100000)
        for i in range(0, 100001):
            QApplication.processEvents()
            self.pBar.setValue(i)

    def dlg_accept(self):
        print('accepted')

    def dlg_reject(self):
        print('reject')

    def dlg_finish(self):
        print('finish')


class dlgForm(QDialog, Ui_Dialog):
    def __init__(self, parent=None, flag=Qt.Dialog):
        super().__init__(parent, flag)
        self.setupUi(self)
        self.btnOk.clicked.connect(self.accept)
        self.btnCancel.clicked.connect(self.reject)
        self.btnAccept.clicked.connect(self.dlg_accept)
        self.btnReject.clicked.connect(self.dlg_reject)
        self.btnDone.clicked.connect(self.dlg_done)

    def dlg_accept(self):
        self.accept()

    def dlg_reject(self):
        self.reject()
        self.setResult(20)

    def dlg_done(self):
        self.done(0)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 25.5 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 27\~29 | Main Window의 버튼 세 개를 슬롯에 연결한다. |
| 33 | `dlgForm(self)` — Dialog 객체를 만든다. 부모로 Main Window(`self`)를 넘긴다. 아직 화면에 보이지는 않는다. |
| 34\~36 | Dialog의 세 시그널을 Main Window의 슬롯에 연결한다. <b>Dialog가 어떻게 닫혔는지를 Main Window가 알게 되는 통로</b>이다. |
| 38\~39 | `dlg.exec()` — modal로 띄우고 <b>닫힐 때까지 이 줄에서 기다린다.</b> 닫히면 result code를 돌려준다. |
| 40 | Dialog가 닫힌 <i>뒤에야</i> Progress Bar가 움직이기 시작한다. |
| 49\~51 | `dlg.open()`은 Dialog를 띄우자마자 돌아온다. 돌려주는 값이 없어 `None`이 출력되고, Dialog가 떠 있는 채로 Progress Bar가 움직인다. 다만 window modal이라 Main Window의 버튼은 누를 수 없다. |
| 57\~59 | `show()`로 띄울 때의 모달 방식을 정한다. 지금은 NonModal이고, 아래 두 줄의 주석(#)을 하나씩 풀어 차이를 볼 수 있다. |
| 65\~67 | `dlg.show()`도 바로 돌아온다. NonModal이므로 Dialog가 떠 있어도 Main Window의 버튼을 누를 수 있다. |
| 69\~74 | 시간이 걸리는 작업을 흉내 낸 함수. Progress Bar의 값을 0부터 100000까지 하나씩 올린다. `QApplication.processEvents()`는 <b>밀려 있는 이벤트를 지금 처리하라</b>는 뜻으로, 이것이 없으면 반복이 끝날 때까지 화면이 멈춘 것처럼 보이고 버튼도 눌리지 않는다. |
| 76\~83 | Dialog의 시그널을 받는 슬롯. 어떤 시그널이 왔는지 출력한다. |
| 86\~89 | Dialog 클래스. 25.3절에서 본 모양 그대로이다. |
| 90\~91 | OK, Cancel 버튼의 `clicked`를 QDialog가 가진 `accept`, `reject` 슬롯에 바로 연결한다. `self.accept`의 self는 Dialog 자신이다. |
| 96\~97 | `self.accept()` → Dialog가 닫히고 accepted 시그널 발생. |
| 99\~101 | `self.reject()` → Dialog가 닫히고 rejected 시그널 발생. 그 다음 줄의 `setResult(20)`이 result code를 20으로 바꾸어, `exec()`의 리턴 값이 20이 된다. |
| 103\~104 | `self.done(0)` → result code 0(Rejected)으로 닫는다. |

> [!WARNING]
> <b>주의 — 같은 이름의 슬롯이 두 클래스에 있습니다</b>
>
> `dlg_accept`와 `dlg_reject`는 `Form`(76\~80번째 줄)에도 있고 `dlgForm`(96\~101번째 줄)에도 있습니다. 이름만 같고 서로 다른 함수입니다. `self.dlg_accept`의 `self`가 어느 클래스 안에서 쓰였는지를 보면 구분됩니다.

## 25.6 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex45_dialog_modal.png" width="259" alt="Main Window"><br><sub>Main Window</sub></td>
<td align="center" valign="bottom"><img src="../images/ex45_dialog_modal_dlg.png" width="259" alt="Dialog"><br><sub>Dialog</sub></td>
<td align="center" valign="bottom"><img src="../images/ex45_dialog_modal_b.png" width="259" alt="open()으로 연 뒤 100%가 된 모습"><br><sub>open()으로 연 뒤 100%가 된 모습</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
# exec() 버튼 → Dialog 에서 OK 클릭
********* exec clicked ********
accepted
finish
exec return 1
# exec() 버튼 → Dialog 에서 Cancel 클릭
********* exec clicked ********
reject
finish
exec return 0
# exec() 버튼 → Dialog 에서 accept() 클릭
********* exec clicked ********
accepted
finish
exec return 1
# exec() 버튼 → Dialog 에서 reject() 클릭
********* exec clicked ********
reject
finish
exec return 20
# exec() 버튼 → Dialog 에서 done() 클릭
********* exec clicked ********
reject
finish
exec return 0
# open() 버튼 → (progress bar 가 다 찬 뒤) Dialog 에서 OK 클릭
********* open clicked ********
open return None
accepted
finish
# show() 버튼 → (progress bar 가 다 찬 뒤) Dialog 에서 Cancel 클릭
********* show clicked ********
show return None
reject
finish
```

| Dialog에서 누른 버튼 | 발생한 시그널 | exec()의 리턴 |
|---|---|---|
| <b>OK, accept()</b> | accepted → finished | 1 (Accepted) |
| <b>Cancel</b> | rejected → finished | 0 (Rejected) |
| <b>reject()</b> | rejected → finished | 20 (setResult로 바꾼 값) |
| <b>done() — done(0)</b> | rejected → finished | 0 |

- <b>exec()</b>: Dialog를 닫은 뒤에야 `exec return`이 출력되고 Progress Bar가 움직인다.
- <b>open(), show()</b>: `return None`이 먼저 출력되고 Dialog가 떠 있는 동안 Progress Bar가 움직인다. 시그널은 나중에 Dialog를 닫을 때 발생한다.
- 104번째 줄을 `self.done(1)`로 바꾸면 accepted → finished, `self.done(5)`로 바꾸면 finished만 발생한다.
- 57번째 줄을 지우고 58번째나 59번째 줄의 주석을 풀면 `show()`로 띄워도 Main Window의 버튼을 누를 수 없게 된다. 그래도 `show()`는 바로 돌아오므로 Progress Bar는 움직인다.

## 25.7 ⑥ 자주 하는 실수

#### ❌ ① show()로 띄운 Dialog가 나타나자마자 사라진다

`dlg = dlgForm()`처럼 부모 없이 만들고 `dlg.show()`를 하면, 슬롯이 끝나는 순간 변수 `dlg`가 없어지면서 Dialog도 함께 없어집니다. `dlgForm(self)`로 부모를 주거나 `self.dlg = dlgForm()`으로 저장해 둡니다. `exec()`는 닫힐 때까지 기다리므로 이 문제가 없습니다.

#### ❌ ② open()이나 show() 바로 다음 줄에서 결과를 읽는다

두 함수는 Dialog가 뜨자마자 돌아오므로, 다음 줄이 실행될 때 사용자는 아직 아무것도 입력하지 않았습니다. 결과는 `accepted` 시그널에 연결한 슬롯에서 읽습니다(26장).

#### ❌ ③ Dialog 클래스에 QMainWindow를 물려준다

`class dlgForm(QMainWindow, Ui_Dialog)`처럼 쓰면 `setupUi`에서 오류가 나거나 `accept`, `exec`가 없다는 오류가 납니다. Dialog 템플릿으로 만든 화면은 `QDialog`와 짝을 맞춥니다.

#### ❌ ④ ImportError: cannot import name 'Ui_Dialog'

UI 클래스의 이름은 `Ui_` + 폼의 objectName입니다. Designer에서 폼의 objectName을 바꿨다면 import하는 이름도 같이 바꿉니다.

#### ❌ ⑤ 창의 X 버튼으로 닫으면 아무 일도 일어나지 않는다고 생각한다

Dialog를 X 버튼이나 <kbd>Esc</kbd> 키로 닫으면 `reject()`가 불린 것과 같아 rejected와 finished가 발생합니다.

> <b>📌 25장 핵심 정리</b>
>
> - 사용자 Dialog는 Designer의 Dialog 템플릿으로 화면을 만들고 `class 이름(QDialog, Ui_Dialog)`로 만든다.
> - `accept()`, `reject()`, `done(r)`로 닫고, 그때 accepted / rejected / finished 시그널이 발생한다.
> - `exec()`는 닫힐 때까지 기다렸다가 result code를 돌려준다. `open()`과 `show()`는 바로 돌아온다.
> - 모달 방식은 exec = ApplicationModal, open = WindowModal, show = NonModal이다.

===================================================== CH 26

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 24장](ch24_qmessagebox.md) &nbsp;|&nbsp; [26장 →](ch26_dialog-data.md)
