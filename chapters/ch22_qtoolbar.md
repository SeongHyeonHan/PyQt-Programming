[📚 목차](../README.md) &nbsp;|&nbsp; [← 21장](ch21_qstatusbar.md) &nbsp;|&nbsp; [23장 →](ch23_qfiledialog.md)

# 22장 QToolBar — 자주 쓰는 명령을 모아 둔 도구 모음

> <b>🎯 이 장에서 배우는 것</b>
>
> - Designer에서 툴 바를 추가하고 action을 올려놓는 방법
> - 메뉴와 툴 바가 같은 action을 함께 쓰는 원리
> - 툴 바에 콤보 박스 같은 Widget을 넣는 방법

## 22.1 ① 역할과 사용 목적

<b>컨트롤 버튼들을 포함하는, 이동이 가능한 형태의 panel widget</b>입니다. 메뉴 안에 들어 있는 명령 가운데 자주 쓰는 것을 아이콘 버튼으로 꺼내 놓아 한 번의 클릭으로 실행하게 합니다. 툴 바는 왼쪽 끝의 손잡이를 끌어 창의 위·아래·왼쪽·오른쪽으로 옮기거나 창 밖으로 떼어 낼 수 있습니다.

## 22.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>floatable</b> | 툴 바가 floating될 수 있는지(창 밖으로 떼어 낼 수 있는지) 여부 | `setFloatable(False)` |
| <b>movable</b> | 툴 바를 끌어서 옮길 수 있는지 여부 | `setMovable(False)` |
| <b>toolButtonStyle</b> | 툴 바에 아이콘과 텍스트를 어떻게 보여 줄 것인가 설정 | `setToolButtonStyle(Qt.ToolButtonTextUnderIcon)` |

| toolButtonStyle의 값 | 모양 |
|---|---|
| <b>ToolButtonIconOnly</b> | 아이콘만 (기본값). 아이콘이 없는 action은 글자가 표시된다 |
| <b>ToolButtonTextOnly</b> | 글자만 |
| <b>ToolButtonTextBesideIcon</b> | 아이콘 옆에 글자 |
| <b>ToolButtonTextUnderIcon</b> | 아이콘 아래에 글자 |

| 메서드 | 내용 |
|---|---|
| <b>addWidget(widget)</b> | 툴 바의 마지막에 widget을 추가한 후 그 widget을 나타내는 action을 리턴 |
| <b>insertWidget(QAction before, widget)</b> | 툴 바에 넘겨진 action 앞에 widget을 추가한 후 action을 리턴 |
| <b>`addAction(action)`</b> | action을 툴 바의 마지막에 추가한다 (Designer에서 끌어다 놓는 것과 같다) |
| <b>`addSeparator()`</b> | 구분선을 추가한다 |

| 시그널 | 내용 |
|---|---|
| <b>actionTriggered(QAction)</b> | 툴 바의 action이 trigger될 때 발생. 어느 action인지 전달한다 |

## 22.3 ③ 사용법 — Designer에서 툴 바 만들기

1. Main Window의 빈 곳에서 <b>마우스 오른쪽 클릭 → "도구 모음 추가"</b>. 메뉴 바 아래에 빈 툴 바(`toolBar`)가 생긴다.
2. 아래쪽 <b>동작 편집기</b>에서 action을 끌어다 툴 바 위에 <b>드래그 드롭</b>하면 툴 바 버튼이 생긴다. action에 icon이 있으면 아이콘 모양으로, 없으면 글자로 표시된다.
3. 툴 바를 오른쪽 클릭하면 "구분자 추가"로 구분선을 넣을 수 있다.

action에 아이콘을 넣으려면 동작 편집기에서 action을 고르고 속성 편집기의 `icon`에서 그림 파일이나 리소스(6장)를 선택합니다. 아래 예제는 그림 파일을 준비하지 않아도 되도록, Qt가 기본으로 가지고 있는 아이콘을 코드에서 넣었습니다.

## 22.4 ③ 코드 예제

"20장의 예제를 사용하여 다음과 같은 Tool Bar를 추가하라."

- 생성된 Action을 이용하여 Tool Bar를 생성하라.
- Tool Bar의 버튼을 누를 시 메뉴를 클릭했을 때와 동일한가 확인하라.
- Tool Bar의 끝에 combo box를 추가하라.

20장 예제의 `gui.ui`에 툴 바를 추가하고, New·Open·Save와 Bold·Italic·Underline action을 올려놓았습니다. 콤보 박스로는 글자 크기를 고릅니다.

🖼️ <b>화면 구성 — ex40_toolbar / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 420 × 300 · windowTitle: <b>Note Pad</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;txtEdit | QTextEdit |   |
| <b>menubar</b> | QMenuBar | 메뉴 바 (Main Window에 처음부터 있다) |
| └&nbsp;menuFile | QMenu | title: <b>&amp;File</b> |
| │&nbsp;└&nbsp;actionNew | QAction | text: <b>&amp;New</b> · shortcut: Ctrl+N · statusTip: 새 문서를 만듭니다 |
| │&nbsp;└&nbsp;actionOpen | QAction | text: <b>&amp;Open</b> · shortcut: Ctrl+O · statusTip: 문서를 엽니다 |
| │&nbsp;└&nbsp;actionSave | QAction | text: <b>&amp;Save</b> · shortcut: Ctrl+S · statusTip: 문서를 저장합니다 |
| │&nbsp;└&nbsp;actionSave_As | QAction | text: <b>Save &amp;As...</b> · statusTip: 다른 이름으로 저장합니다 |
| │&nbsp;└&nbsp;(구분선) | separator |   |
| │&nbsp;└&nbsp;actionPrint | QAction | text: <b>&amp;Print</b> · shortcut: Ctrl+P · enabled: false |
| │&nbsp;└&nbsp;(구분선) | separator |   |
| │&nbsp;└&nbsp;actionClose | QAction | text: <b>&amp;Close</b> · shortcut: Ctrl+F4 · statusTip: 프로그램을 끝냅니다 |
| └&nbsp;menuEdit | QMenu | title: <b>&amp;Edit</b> |
| │&nbsp;└&nbsp;actionCopy | QAction | text: <b>&amp;Copy</b> · shortcut: Ctrl+C |
| │&nbsp;└&nbsp;actionCut | QAction | text: <b>Cu&amp;t</b> · shortcut: Ctrl+X |
| │&nbsp;└&nbsp;actionPaste | QAction | text: <b>&amp;Paste</b> · shortcut: Ctrl+V |
| │&nbsp;└&nbsp;(구분선) | separator |   |
| │&nbsp;└&nbsp;actionUndo | QAction | text: <b>&amp;Undo</b> · shortcut: Ctrl+Z |
| │&nbsp;└&nbsp;actionRedo | QAction | text: <b>&amp;Redo</b> · shortcut: Ctrl+Y |
| │&nbsp;└&nbsp;(구분선) | separator |   |
| │&nbsp;└&nbsp;actionFont | QAction | text: <b>&amp;Font</b> · shortcut: Ctrl+F |
| │&nbsp;└&nbsp;actionBold | QAction | text: <b>&amp;Bold</b> · checkable: true |
| │&nbsp;└&nbsp;actionItalic | QAction | text: <b>&amp;Italic</b> · checkable: true |
| │&nbsp;└&nbsp;actionUnderline | QAction | text: <b>U&amp;nderline</b> · checkable: true |
| │&nbsp;└&nbsp;(구분선) | separator |   |
| │&nbsp;└&nbsp;actionAbout | QAction | text: <b>&amp;About</b> |
| <b>statusbar</b> | QStatusBar | 상태 바 (Main Window에 처음부터 있다) |
| <b>toolBar</b> | QToolBar | Main Window 오른쪽 클릭 → 도구 모음 추가 |
| └&nbsp;actionNew | QAction | text: <b>&amp;New</b> · shortcut: Ctrl+N · statusTip: 새 문서를 만듭니다 |
| └&nbsp;actionOpen | QAction | text: <b>&amp;Open</b> · shortcut: Ctrl+O · statusTip: 문서를 엽니다 |
| └&nbsp;actionSave | QAction | text: <b>&amp;Save</b> · shortcut: Ctrl+S · statusTip: 문서를 저장합니다 |
| └&nbsp;(구분선) | separator |   |
| └&nbsp;actionBold | QAction | text: <b>&amp;Bold</b> · checkable: true |
| └&nbsp;actionItalic | QAction | text: <b>&amp;Italic</b> · checkable: true |
| └&nbsp;actionUnderline | QAction | text: <b>U&amp;nderline</b> · checkable: true |
| └&nbsp;(구분선) | separator |   |

📄 <b>[ex40_toolbar / Main.py](../examples/ex40_toolbar/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtGui import QFont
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

        # ---------- action 에 아이콘 넣기 (Qt 가 기본으로 가진 아이콘 사용) ----------
        style = self.style()
        self.actionNew.setIcon(style.standardIcon(QStyle.SP_FileIcon))
        self.actionOpen.setIcon(style.standardIcon(QStyle.SP_DialogOpenButton))
        self.actionSave.setIcon(style.standardIcon(QStyle.SP_DialogSaveButton))

        # ---------- 툴 바에 widget 추가 : 글자 크기를 고르는 콤보 박스 ----------
        self.cmbSize = QComboBox()
        self.cmbSize.addItems(['9', '12', '16', '24'])
        self.toolBar.addWidget(self.cmbSize)
        self.cmbSize.currentTextChanged.connect(self.set_size)

        # ---------- 연결은 메뉴 예제와 같다 (action 에 한 번만 연결) ----------
        self.actionNew.triggered.connect(self.newFile)
        self.actionOpen.triggered.connect(self.openFile)
        self.actionSave.triggered.connect(self.saveFile)
        self.actionSave_As.triggered.connect(self.saveAsFile)
        self.actionClose.triggered.connect(self.closeApp)
        self.actionBold.toggled.connect(self.set_bold)
        self.actionItalic.toggled.connect(self.txtEdit.setFontItalic)
        self.actionUnderline.toggled.connect(self.txtEdit.setFontUnderline)

        # 툴 바의 버튼이 눌리면 actionTriggered(QAction) 이 발생한다
        self.toolBar.actionTriggered.connect(self.toolbar_triggered)

    def newFile(self):
        print('newFile')

    def openFile(self):
        print('openFile')

    def saveFile(self):
        print('saveFile')

    def saveAsFile(self):
        print('saveAsFile')

    def closeApp(self):
        QApplication.exit()

    def set_bold(self, checked):
        if checked:
            self.txtEdit.setFontWeight(QFont.Bold)
        else:
            self.txtEdit.setFontWeight(QFont.Normal)

    def set_size(self, text):
        self.txtEdit.setFontPointSize(int(text))

    def toolbar_triggered(self, action):
        print('툴 바 :', action.text())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 22.5 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 화면 | 구성표의 `toolBar` 아래에 적힌 action 이름이 `menuFile`, `menuEdit` 아래의 이름과 <b>같다</b>. 같은 action 객체를 메뉴와 툴 바 두 곳에 넣은 것이다. |
| 21\~24 | `self.style().standardIcon(…)`은 Qt가 기본으로 가진 아이콘을 돌려준다. `QStyle.SP_FileIcon`(문서), `SP_DialogOpenButton`(폴더 열기), `SP_DialogSaveButton`(디스크) 같은 이름으로 고른다. `setIcon()`으로 action에 넣으면 <b>메뉴와 툴 바 양쪽에</b> 아이콘이 표시된다. |
| 27\~30 | 콤보 박스를 코드에서 만들어 `self.toolBar.addWidget()`으로 툴 바의 끝에 넣는다. Designer에서는 툴 바에 action만 올릴 수 있기 때문이다. 고른 글자가 바뀌면 `set_size`가 실행된다(17장). |
| 33\~40 | 20장 예제와 <b>똑같은</b> 연결이다. 툴 바 버튼을 위한 연결은 따로 없다. action에 연결해 두었으므로, 메뉴에서 선택하든 툴 바 버튼을 누르든 같은 슬롯이 실행된다. |
| 43 | 툴 바의 `actionTriggered(QAction)`를 연결한다. |
| 66\~67 | 콤보 박스의 글자(`'16'`)를 `int()`로 숫자로 바꿔 Text Edit의 글자 크기를 정한다. |
| 69\~70 | trigger된 action의 글자를 출력한다. |

## 22.6 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex40_toolbar.png" width="321" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex40_toolbar_b.png" width="321" alt="툴 바의 Bold를 누르고 크기 16을 고른 뒤 입력"><br><sub>툴 바의 Bold를 누르고 크기 16을 고른 뒤 입력</sub></td>
<td align="center" valign="bottom"><img src="../images/ex40_toolbar_edit.png" width="142" alt="이때의 Edit 메뉴"><br><sub>이때의 Edit 메뉴</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
# 툴 바의 New 버튼 클릭
툴 바 : &New
newFile
# 메뉴 File > New 선택
툴 바 : &New
newFile
# 툴 바의 Bold 버튼 클릭
툴 바 : &Bold
```

- 툴 바의 New 버튼을 눌러도 메뉴에서 New를 선택했을 때와 똑같이 `newFile`이 출력된다. <b>동일하다.</b>
- 툴 바의 Bold 버튼을 눌렀더니 Edit 메뉴의 Bold에도 체크가 되었다. 같은 action이기 때문이다.
- 메뉴에서 New를 선택했을 때도 `툴 바 : &New`가 출력되었다. `actionTriggered`는 '툴 바 버튼이 눌렸을 때'가 아니라 '툴 바에 들어 있는 action이 trigger될 때' 발생한다(실행해서 확인).
- checkable action인 Bold는 `triggered`에 연결한 슬롯이 없어 `툴 바 : &Bold`만 출력되었다.

## 22.7 ⑥ 자주 하는 실수

#### ❌ ① 툴 바 버튼용 슬롯을 따로 만들어 또 연결한다

action의 `triggered`에 이미 슬롯을 연결했다면 툴 바를 위한 연결은 필요 없습니다. `actionTriggered`에 같은 동작을 또 연결하면 한 번 누를 때 두 번 실행됩니다.

#### ❌ ② 툴 바 버튼이 아이콘이 아니라 글자로 나온다

그 action에 icon이 없습니다. 동작 편집기에서 icon을 정하거나 코드에서 `setIcon()`을 부릅니다.

#### ❌ ③ Designer에서 툴 바에 콤보 박스를 끌어다 놓으려고 한다

Designer의 툴 바에는 action만 올릴 수 있습니다. 다른 Widget은 코드에서 만들어 `addWidget()`으로 넣습니다.

#### ❌ ④ 툴 바를 닫았더니 다시 나오지 않는다

실행 중에 툴 바나 메뉴 바를 오른쪽 클릭하면 툴 바를 숨기는 메뉴가 나옵니다. 같은 메뉴에서 다시 체크하면 나타납니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - `__init__`에 `self.toolBar.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)`을 추가해 보세요. (`from PyQt5.QtCore import Qt`가 필요합니다.)
> - Designer에서 Close action도 툴 바에 올려 보세요. Main.py를 고쳐야 하나요?

> <b>📌 22장 핵심 정리</b>
>
> - 툴 바는 Main Window 오른쪽 클릭 → "도구 모음 추가"로 만들고, 동작 편집기의 action을 끌어다 놓는다.
> - 메뉴와 툴 바는 같은 action을 함께 쓴다. 슬롯은 action에 한 번만 연결한다.
> - action이 아닌 Widget은 코드에서 `toolBar.addWidget()`으로 넣는다.

===================================================== CH 23

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 21장](ch21_qstatusbar.md) &nbsp;|&nbsp; [23장 →](ch23_qfiledialog.md)
