[📚 목차](../README.md) &nbsp;|&nbsp; [← 19장](ch19_slider-dial-scrollbar.md) &nbsp;|&nbsp; [21장 →](ch21_qstatusbar.md)

# 20장 메뉴 — QMenuBar, QMenu, QAction

> <b>🎯 이 장에서 배우는 것</b>
>
> - 메뉴를 이루는 세 가지 클래스(QMenuBar, QMenu, QAction)의 관계
> - Designer에서 메뉴와 action을 만드는 방법
> - action의 triggered, toggled 시그널에 슬롯을 연결하는 방법
> - 단축키, 체크할 수 있는 메뉴 항목, 구분선 만들기

## 20.1 ① 역할과 사용 목적

지금까지는 버튼을 눌러 기능을 실행했습니다. 기능이 많아지면 버튼을 다 늘어놓을 수 없으므로, 대부분의 프로그램은 창의 맨 위에 <b>메뉴</b>를 둡니다. 메뉴는 세 가지 클래스로 이루어집니다.

| 클래스 | 역할 |
|---|---|
| <b>QMenuBar</b> | <b>프로그램 상단에 위치하는 메뉴 막대를 생성하는 widget.</b> Pull Down 메뉴 item을 가지는 수평 메뉴 바이다. Main Window에는 처음부터 하나 들어 있다. |
| <b>QMenu</b> | <b>메뉴 바, context 메뉴에서 하위 메뉴를 추가하기 위한 widget.</b> 메뉴 바에 보이는 '파일', '편집' 같은 상위 메뉴 하나가 QMenu 객체 하나이다. |
| <b>QAction</b> | <b>UI에서 수행할 수 있는 명령을 추상화한 클래스.</b> 상위 메뉴를 클릭하면 나타나는 popup item('새 파일', '열기' 등) 하나하나가 QAction 객체이다. |

<p align="center">
<img src="../images/fig05.png" width="580" alt="메뉴의 구성. 막대 전체가 QMenuBar, 상위 메뉴 하나가 QMenu, 펼쳤을 때 나오는 항목 하나가 QAction이다.">
<br><sub>메뉴의 구성. 막대 전체가 QMenuBar, 상위 메뉴 하나가 QMenu, 펼쳤을 때 나오는 항목 하나가 QAction이다.</sub>
</p>

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>pull down 메뉴</b>: 메뉴 바의 이름을 누르면 아래로 펼쳐지는 메뉴. 마우스 클릭이나 short cut 키에 의해 표시된다.
> - <b>context 메뉴</b>: 마우스 오른쪽 버튼을 누르면 그 자리에 나타나는 메뉴.
> - <b>action</b>: '새 파일 만들기'처럼 사용자가 시킬 수 있는 <i>명령 하나</i>. 텍스트, 아이콘, short cut key 등을 가진다.

### 왜 메뉴 항목을 따로 'action'이라는 객체로 만들까?

- 프로그램에서 일반적으로 많은 명령들은 메뉴, 툴 바 버튼, shortcut 키로 호출된다.
- 사용자들은 그 명령들이 사용된 UI에 관계없이 모두 같은 기능을 할 것으로 예상한다.
- UI는 다르지만 동작은 같은 동작 → 각 명령을 action으로 표현한다.
  - 예) 툴 바 아이콘 중 bold를 클릭하면 메뉴 바의 bold 메뉴도 체크가 된다.
- Action은 보통 widget에 추가되어 사용된다 → 메뉴와 툴 바에 추가되어 동기화된다.

즉 '저장'이라는 action을 하나 만들어 두고 메뉴에도 넣고 툴 바에도 넣으면, 어느 쪽을 눌러도 같은 슬롯이 실행됩니다. 슬롯은 action에 <b>한 번만</b> 연결하면 됩니다. 22장에서 직접 확인합니다.

## 20.2 ② 주요 속성과 함수

### QMenu

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>title</b> | 메뉴에 표시될 title. &amp;와 조합하여 shortcut 키를 만든다 | `setTitle('&File')`, `title()` |
| <b>tearOffEnabled</b> | 메뉴를 잘라서 독립적인 윈도우로 구성 | `setTearOffEnabled(True)` |

| QMenu의 시그널 | 내용 |
|---|---|
| <b>aboutToShow()</b> | 메뉴가 표시되면(펼쳐지기 직전에) 발생 |
| <b>aboutToHide()</b> | 메뉴가 사라지면 발생 |
| <b>hovered(QAction)</b> | action item 위를 마우스로 이동할 경우 발생 |
| <b>triggered(QAction)</b> | action item을 선택하면 발생. <b>어느 action이 선택됐는지</b>를 슬롯에 전달한다 |

### 메뉴 글자의 &amp; — Alt 단축 글자

메뉴 item의 text에 `&`를 사용하면 Alt 키와 함께 눌러 shortcut 기능을 수행합니다. title을 `&File`로 하면 F에 밑줄이 생기고 <kbd>Alt</kbd>+<kbd>F</kbd>로 메뉴가 열립니다. 메뉴가 열린 상태에서는 밑줄 친 글자만 눌러도 그 항목이 선택됩니다.

- 실제 '&amp;' 문자를 보여 주려면 `&&`를 쓴다.
- 운영체제 설정에 따라 Alt 키를 눌러야 밑줄이 보이기도 한다.

### QAction

action에는 icon, menu text, shortcut, status text, tooltip, What's This? text가 포함됩니다. Designer에서는 <b>동작 편집기(Action Editor)</b>에서 action을 추가, 삭제, 편집할 수 있습니다.

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>text</b> | 메뉴에 표시될 글자 | `setText('&New')`, `text()` |
| <b>icon</b> | 메뉴 바: 메뉴 text 왼편의 아이콘, 툴 바: 툴 버튼의 아이콘 | `setIcon(QIcon('파일'))` |
| <b>iconText</b> | 툴 바에 아이콘과 함께 표시될 문자열 | `setIconText('새 파일')` |
| <b>shortcut</b> | action에 배정될 키 조합에 의한 단축 키 | `setShortcut('Ctrl+N')` |
| <b>statusTip</b> | 상태 바에 표시될 문자열 (마우스를 올렸을 때) | `setStatusTip('…')` |
| <b>checkable</b> | 체크 표시를 켜고 끌 수 있는 항목으로 만든다 | `setCheckable(True)`, `isChecked()` |
| <b>enabled</b> | 선택할 수 있는지 여부. 끄면 회색으로 표시된다 | `setEnabled(False)` |

| QAction의 시그널 | 내용 |
|---|---|
| <b>triggered(bool check)</b> | action이 활성화될 경우 발생 → 메뉴 클릭, 툴 바 버튼 클릭, shortcut 키 누름, `trigger()` 호출. <b>가장 많이 쓰는 시그널</b> |
| <b>toggled(bool check)</b> | checkable action의 check 상태가 변할 경우 발생 → `setChecked()`, `toggle()`로도 발생 |
| <b>hovered()</b> | 마우스가 위에서 움직일 경우 발생 |
| <b>changed()</b> | action에 변화가 있을 경우(글자, 체크 상태 등이 바뀌면) 발생 |

| QAction의 슬롯 | 내용 |
|---|---|
| <b>trigger()</b> | 코드에서 이 action을 실행시킨다. `activate(QAction.Trigger)`를 편리하게 쓰기 위한 함수 |
| <b>hover()</b> | `activate(QAction.Hover)`를 편리하게 쓰기 위한 함수 |
| <b>toggle()</b> | checked 상태를 반대로 바꾼다 |
| <b>상태 변경 슬롯</b> | `setDisabled(bool)`, `setEnabled(bool)`, `setChecked(bool)`, `setVisible(bool)` |

`activate(event)` 메서드는 action이 시그널을 발생시키도록 할 때 사용합니다(Hover, Trigger).

> [!TIP]
> <b>더 알아보기 — triggered와 toggled, 무엇을 쓸까?</b>
>
> 10장의 버튼과 같은 관계입니다. `triggered`는 사용자가 항목을 <i>선택했을 때</i>만 발생하고, `toggled`는 체크 상태가 <i>바뀔 때마다</i>(코드에서 `setChecked()`로 바꿔도) 발생합니다. 보통 항목에는 `triggered`, 체크할 수 있는 항목에는 `toggled`를 연결하면 됩니다.

## 20.3 ③ 사용법 — Designer에서 메뉴 만들기

1. 새 폼을 <b>Main Window</b>로 만든다. 맨 위에 <i>"여기에 입력하십시오"</i>라고 적힌 메뉴 바가 있다.
2. "여기에 입력하십시오"를 <b>더블 클릭</b>하고 `&File`을 입력한 뒤 <kbd>Enter</kbd>. 상위 메뉴(QMenu)가 만들어지고 objectName은 `menuFile`이 된다.
3. File 메뉴 아래에 새로 생긴 "여기에 입력하십시오"를 더블 클릭해 `&New`를 입력한다. popup item(QAction)이 만들어지고 objectName은 `actionNew`가 된다.
4. 같은 방법으로 항목을 계속 추가한다. <b>"구분자 추가"</b>를 더블 클릭하면 구분선이 들어간다.
5. 아래쪽 <b>동작 편집기</b> 탭에 지금까지 만든 action이 모두 보인다. action을 선택하고 속성 편집기에서 `shortcut`, `checkable`, `enabled`, `statusTip` 등을 정한다. shortcut 칸을 클릭하고 실제로 <kbd>Ctrl</kbd>+<kbd>N</kbd>을 누르면 입력된다.

> [!WARNING]
> <b>주의 — objectName은 입력한 글자로 자동으로 정해집니다</b>
>
> `&New`를 입력하면 `actionNew`, `Save &As...`를 입력하면 `actionSave_As`처럼 Designer가 이름을 만듭니다. <b>한글로 입력하면</b> `action`, `action_2`처럼 뜻을 알 수 없는 이름이 되므로, 속성 편집기에서 objectName을 알아보기 쉽게 고쳐 둡니다. Main.py에서는 이 이름으로 action을 부릅니다.

## 20.4 ③ 코드 예제 — Note Pad의 메뉴

"[예제1] 다음과 같이 메뉴를 구성하라." 메모장(Note Pad) 모양의 창에 File, Edit 메뉴를 만들고, <b>triggered signal을 사용하여 각 action마다 다음 기능을 하는 슬롯 함수를 만들어 연결</b>합니다.

| 메뉴 항목 | 동작 |
|---|---|
| <b>File &gt; New</b> | "newFile" 출력 |
| <b>File &gt; Open</b> | "openFile" 출력 |
| <b>File &gt; Save</b> | "saveFile" 출력 |
| <b>File &gt; Save As</b> | "saveAsFile" 출력 |
| <b>File &gt; Print</b> | 선택할 수 없게 한다 (enabled 끔) |
| <b>File &gt; Close</b> | 프로그램 종료 — `QApplication.exit()` 호출 |
| <b>Edit &gt; Bold, Italic, Underline</b> | checkable — 체크 표시가 켜졌다 꺼졌다 한다 |

가운데에는 글을 쓸 수 있는 Text Edit(`txtEdit`)를 놓아, Edit 메뉴가 실제로 동작하게 했습니다.

🖼️ <b>화면 구성 — ex38_menu / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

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

📄 <b>[ex38_menu / Main.py](../examples/ex38_menu/Main.py)</b>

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

        # ---------- File 메뉴 : action 마다 슬롯을 만들어 triggered 에 연결 ----------
        self.actionNew.triggered.connect(self.newFile)
        self.actionOpen.triggered.connect(self.openFile)
        self.actionSave.triggered.connect(self.saveFile)
        self.actionSave_As.triggered.connect(self.saveAsFile)
        self.actionClose.triggered.connect(self.closeApp)

        # ---------- Edit 메뉴 : 이미 있는 슬롯에 바로 연결 ----------
        self.actionCopy.triggered.connect(self.txtEdit.copy)
        self.actionCut.triggered.connect(self.txtEdit.cut)
        self.actionPaste.triggered.connect(self.txtEdit.paste)
        self.actionUndo.triggered.connect(self.txtEdit.undo)
        self.actionRedo.triggered.connect(self.txtEdit.redo)

        # checkable action : 체크 상태가 바뀌면 toggled(bool) 이 발생한다
        self.actionBold.toggled.connect(self.set_bold)
        self.actionItalic.toggled.connect(self.txtEdit.setFontItalic)
        self.actionUnderline.toggled.connect(self.txtEdit.setFontUnderline)

        # 메뉴(QMenu)의 triggered 는 선택된 QAction 을 전달한다
        self.menuEdit.triggered.connect(self.edit_triggered)

    def newFile(self):
        print('newFile')

    def openFile(self):
        print('openFile')

    def saveFile(self):
        print('saveFile')

    def saveAsFile(self):
        print('saveAsFile')

    def closeApp(self):
        QApplication.exit()                 # 프로그램 종료

    def set_bold(self, checked):
        if checked:
            self.txtEdit.setFontWeight(QFont.Bold)
        else:
            self.txtEdit.setFontWeight(QFont.Normal)

    def edit_triggered(self, action):
        print('Edit 메뉴 :', action.text(), '/ checked :', action.isChecked())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 20.5 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 화면 | 구성표 아래쪽의 `menubar` → `menuFile`(QMenu) → `actionNew`(QAction)… 순서가 메뉴의 구조이다. 메뉴와 action은 모두 Designer에서 만들었으므로 Main.py에서는 `self.actionNew`처럼 이름으로 바로 쓸 수 있다. |
| 2 | 글자를 굵게 할 때 쓰는 `QFont`를 import한다. |
| 21\~25 | <b>action의 `triggered` 시그널에 슬롯을 연결한다.</b> 버튼의 `clicked`를 연결하던 것과 모양이 같다: `self.action이름.triggered.connect(self.슬롯)`. |
| 28\~32 | 슬롯을 따로 만들지 않고, Text Edit가 이미 가지고 있는 슬롯(`copy`, `cut`, `paste`, `undo`, `redo`)에 바로 연결했다(4장의 '이미 있는 슬롯에 연결하기'). |
| 35\~37 | checkable action의 `toggled(bool)`을 연결한다. 체크되면 True, 풀리면 False가 슬롯에 전달된다. Italic과 Underline은 Text Edit의 `setFontItalic(bool)`, `setFontUnderline(bool)`이 그 값을 그대로 받을 수 있어 바로 연결했다. |
| 40 | <b>QMenu의 `triggered(QAction)`</b>을 연결한다. Edit 메뉴 안의 어느 항목을 선택하든 이 슬롯이 실행되고, 선택된 action이 전달된다. 항목마다 따로 연결하지 않고 한꺼번에 처리하고 싶을 때 쓴다(11장의 버튼 그룹과 같은 생각). |
| 42\~52 | File 메뉴의 슬롯들. 문제의 조건대로 이름을 출력한다. `triggered`는 bool 값을 하나 전달하지만 쓰지 않으므로 받지 않았다. |
| 54\~55 | `QApplication.exit()`은 이벤트 루프를 끝내 프로그램을 종료한다. |
| 57\~61 | 굵게는 True/False가 아니라 굵기 값(`QFont.Bold`, `QFont.Normal`)을 넘겨야 해서 슬롯을 따로 만들었다. |
| 63\~64 | 전달받은 action의 글자와 체크 상태를 출력한다. |

## 20.6 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex38_menu.png" width="415" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex38_menu_file.png" width="168" alt="File 메뉴를 펼친 모습"><br><sub>File 메뉴를 펼친 모습</sub></td>
<td align="center" valign="bottom"><img src="../images/ex38_menu_edit2.png" width="184" alt="Bold를 체크한 뒤의 Edit 메뉴"><br><sub>Bold를 체크한 뒤의 Edit 메뉴</sub></td>
</tr>
</table>

<p align="center">
<img src="../images/ex38_menu_b.png" width="420" alt="Bold를 체크하고 글자를 입력한 화면">
<br><sub>Bold를 체크하고 글자를 입력한 화면</sub>
</p>

<b>실행 결과 (터미널 출력)</b>

```text
# File > New, Open, Save, Save As 를 차례로 선택
newFile
openFile
saveFile
saveAsFile
# Edit > Bold 선택 (체크됨)
Edit 메뉴 : &Bold / checked : True
```

- Print는 enabled를 꺼 두어 회색으로 보이고 선택되지 않는다.
- shortcut을 정한 항목은 오른쪽에 키 이름이 표시된다. 메뉴를 열지 않고 <kbd>Ctrl</kbd>+<kbd>N</kbd>만 눌러도 `newFile`이 출력된다.
- 마지막 줄의 `&Bold`처럼 `action.text()`는 `&`가 들어 있는 글자를 그대로 돌려준다.

## 20.7 ⑥ 자주 하는 실수

#### ❌ ① AttributeError: 'Form' object has no attribute 'actionNew'

Designer에서 만들어진 action의 objectName과 코드의 이름이 다른 경우입니다. 동작 편집기에서 실제 이름을 확인합니다. 한글로 입력한 항목은 이름이 `action`, `action_2`…로 되어 있습니다.

#### ❌ ② 메뉴가 아니라 메뉴 바(menubar)나 상위 메뉴(menuFile)에 clicked를 연결하려고 한다

메뉴에는 `clicked` 시그널이 없습니다. 항목 하나의 동작은 <b>action의 `triggered`</b>에 연결합니다.

#### ❌ ③ shortcut이 동작하지 않는다

같은 단축키를 두 action에 정하면 어느 쪽도 실행되지 않습니다. 또 입력 Widget이 그 키를 먼저 쓰는 경우가 있습니다. 예를 들어 Text Edit에 커서가 있을 때의 <kbd>Ctrl</kbd>+<kbd>C</kbd>는 Text Edit가 직접 처리합니다.

#### ❌ ④ 체크 표시가 나타나지 않는다

action의 `checkable` 속성이 꺼져 있습니다. 동작 편집기에서 action을 고르고 checkable에 체크합니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - File 메뉴에 'Recent'라는 하위 메뉴를 만들어 보세요. 항목을 입력한 뒤 그 오른쪽의 `+` 표시를 누르면 하위 메뉴가 생깁니다.
> - 40번째 줄의 `menuEdit`를 `menuFile`로 바꾸고 슬롯에서 `action.text()`를 출력해 보세요. File 메뉴의 항목을 선택하면 슬롯이 몇 개 실행되나요?

> <b>📌 20장 핵심 정리</b>
>
> - 메뉴 바는 QMenuBar, 상위 메뉴는 QMenu, 펼쳤을 때의 항목은 QAction이다.
> - Designer에서 "여기에 입력하십시오"를 더블 클릭해 메뉴와 action을 만들고, 동작 편집기에서 shortcut·checkable 등을 정한다.
> - 항목을 선택했을 때의 동작은 `self.action이름.triggered.connect(슬롯)`으로 연결한다.
> - checkable action은 `toggled(bool)`로 체크 상태를 받는다.
> - 글자 앞의 `&`는 Alt 단축 글자를 만든다.

===================================================== CH 21

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 19장](ch19_slider-dial-scrollbar.md) &nbsp;|&nbsp; [21장 →](ch21_qstatusbar.md)
