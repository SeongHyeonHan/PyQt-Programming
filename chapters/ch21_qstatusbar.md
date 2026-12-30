[📚 목차](../README.md) &nbsp;|&nbsp; [← 20장](ch20_menu.md) &nbsp;|&nbsp; [22장 →](ch22_qtoolbar.md)

# 21장 QStatusBar — 창 아래의 상태 표시줄

> <b>🎯 이 장에서 배우는 것</b>
>
> - 상태 바에 표시되는 세 가지 정보(temporary, normal, permanent)의 차이
> - showMessage()로 잠깐 보이는 메시지 띄우기
> - 상태 바에 Label이나 Progress Bar 같은 Widget 넣기

## 21.1 ① 역할과 사용 목적

<b>윈도우의 하단에 수평으로 위치해 정보를 제공해 주는 widget</b>입니다. Main Window에는 처음부터 하나(`statusbar`) 들어 있습니다. 5장에서 버튼의 `statusTip`이 표시되던 곳이 바로 여기입니다. 상태 바에 표시되는 정보(상태 표시 지시자)는 세 종류입니다.

| 종류 | 내용 | 넣는 방법 |
|---|---|---|
| <b>Temporary</b> | 상태 표시줄에 잠시 나타났다가 사라짐 → 도구 설명, 메뉴 항목 설명 | `showMessage()` |
| <b>Normal</b> | 상태 표시줄의 일부를 차지하고, 임시 메시지에 의해 사라질 수 있음 → 워드 프로세서의 페이지 정보, 줄 번호 정보 | `addWidget()` |
| <b>Permanent</b> | 사라지지 않음 → Caps, Ins 같은 모드 정보 표시에 주로 사용 | `addPermanentWidget()` |

Normal은 <b>왼쪽</b>부터, Permanent는 <b>오른쪽</b>부터 놓입니다. Temporary 메시지는 왼쪽에 표시되면서 Normal 영역을 가립니다.

## 21.2 ② 주요 속성과 함수

| 메서드 | 내용 |
|---|---|
| <b>addWidget(widget, int s)</b> | widget을 추가(왼쪽). s: widget의 크기(늘어나는 비율). 생략하면 0 |
| <b>addPermanentWidget(widget, int s)</b> | widget을 추가(오른쪽). s = 0: 최소 공간 할당. s는 widget의 크기 계산에 사용(비율 개념) |
| <b>removeWidget(widget)</b> | 해당 widget을 상태 바에서 뺀다 |

| 슬롯 | 내용 |
|---|---|
| <b>showMessage(msg, int time_out)</b> | normal 메시지를 지우고(가리고) temporary 메시지를 표시한다. time_out은 표시할 시간(ms, 1000 = 1초). 생략하거나 0이면 다음 메시지가 올 때까지 계속 보인다 |
| <b>clearMessage()</b> | temporary 메시지를 지운다 |

| 시그널 / 함수 | 내용 |
|---|---|
| <b>`messageChanged(str)`</b> | temporary 메시지가 바뀔 때 발생. 메시지가 지워지면 빈 문자열이 전달된다 |
| <b>`currentMessage()`</b> | 지금 표시 중인 temporary 메시지를 돌려준다 |

> [!TIP]
> <b>더 알아보기 — 상태 바에 넣는 Widget은 코드에서 만듭니다</b>
>
> Designer에서는 상태 바 위에 Widget을 끌어다 놓을 수 없습니다. 상태 바에 넣을 Label이나 Progress Bar는 Main.py에서 `QLabel()`, `QProgressBar()`처럼 직접 만든 뒤 `addWidget()`, `addPermanentWidget()`으로 넣습니다. 나중에 다시 쓰려면 `self.lblDate`처럼 `self.`을 붙여 저장해 둡니다.

## 21.3 ③ 코드 예제

"[예제2] 다음 프로그램을 통해 status bar를 이해하라."

- normal indicator: 시작 시 현재 날짜 표시
- permanent indicator: progress bar. 창의 스크롤 바와 연동
- 달력에서 클릭한 날짜를 temporary 메시지로 표시

달력은 위젯 상자의 <b>Calendar Widget</b>(QCalendarWidget)이고, 그 아래에 Horizontal Scroll Bar를 놓았습니다.

🖼️ <b>화면 구성 — ex39_statusbar / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 380 × 330 · windowTitle: <b>QStatusBar 연습</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;calendar | QCalendarWidget |   |
| └&nbsp;hsbProgress | QScrollBar | orientation: Horizontal |
| <b>statusbar</b> | QStatusBar | 상태 바 (Main Window에 처음부터 있다) |

📄 <b>[ex39_statusbar / Main.py](../examples/ex39_statusbar/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtCore import QDate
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

        # (1) normal indicator : 왼쪽에 놓인다. 시작할 때 오늘 날짜를 표시
        self.lblDate = QLabel(QDate.currentDate().toString('yyyy년 MM월 dd일'))
        self.statusbar.addWidget(self.lblDate)

        # (2) permanent indicator : 오른쪽에 놓이고 가려지지 않는다
        self.pBar = QProgressBar()
        self.pBar.setRange(0, 100)
        self.pBar.setMaximumWidth(130)
        self.statusbar.addPermanentWidget(self.pBar)

        # 스크롤 바를 움직이면 상태 바의 progress bar 가 따라 변한다
        self.hsbProgress.setRange(0, 100)
        self.hsbProgress.valueChanged.connect(self.pBar.setValue)

        # (3) temporary 메시지 : 달력에서 날짜를 클릭하면 3초 동안 표시
        self.calendar.clicked.connect(self.show_date)

    def show_date(self, date):
        msg = date.toString('yyyy년 MM월 dd일') + ' 을(를) 클릭했습니다'
        self.statusbar.showMessage(msg, 3000)       # 3000 ms = 3초


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 21.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 2 | 날짜를 다루는 `QDate`를 import한다. |
| 21\~22 | 오늘 날짜를 글자로 가진 Label을 만들어 `addWidget()`으로 상태 바의 왼쪽에 넣는다(normal). `QDate.currentDate()`는 오늘 날짜를, `toString('yyyy년 MM월 dd일')`은 그 날짜를 정한 모양의 문자열로 돌려준다. yyyy는 네 자리 연도, MM은 두 자리 월, dd는 두 자리 일이다. |
| 25\~28 | Progress Bar를 만들어 `addPermanentWidget()`으로 오른쪽에 넣는다(permanent). 너무 길어지지 않게 최대 너비를 130으로 정했다. |
| 31\~32 | 스크롤 바의 `valueChanged`를 Progress Bar의 `setValue`에 바로 연결한다(19장). 두 Widget의 범위를 0\~100으로 맞췄다. |
| 35 | QCalendarWidget의 `clicked(QDate)` 시그널은 날짜를 클릭하면 발생하고, 클릭한 날짜를 전달한다. |
| 37\~39 | 전달받은 날짜로 문자열을 만들어 `showMessage(msg, 3000)`으로 3초 동안 표시한다(temporary). |

## 21.5 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex39_statusbar_b.png" width="263" alt="스크롤 바를 가운데로 옮긴 화면"><br><sub>스크롤 바를 가운데로 옮긴 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex39_statusbar_c.png" width="263" alt="26일을 클릭한 직후"><br><sub>26일을 클릭한 직후</sub></td>
<td align="center" valign="bottom"><img src="../images/ex39_statusbar_d.png" width="263" alt="3초가 지난 뒤"><br><sub>3초가 지난 뒤</sub></td>
</tr>
</table>

<b>Temporary 메시지가 표시될 때 normal과 permanent indicator의 상태를 살펴봅니다.</b>

- 가운데 그림: temporary 메시지가 나타나면서 왼쪽의 오늘 날짜(normal)가 <b>가려졌다</b>.
- 오른쪽의 Progress Bar(permanent)는 메시지가 있어도 <b>그대로 보인다</b>.
- 오른쪽 그림: 3초가 지나 메시지가 사라지면 normal indicator가 다시 나타난다.

## 21.6 ⑥ 자주 하는 실수

#### ❌ ① 계속 보여야 하는 정보를 showMessage()로 표시한다

temporary 메시지는 마우스가 메뉴나 statusTip이 있는 버튼 위를 지나가기만 해도 다른 글자로 바뀌거나 지워집니다. 계속 보여야 하는 정보는 Label을 만들어 `addWidget()`이나 `addPermanentWidget()`으로 넣습니다.

#### ❌ ② 시간을 초 단위로 적는다

`showMessage(msg, 3)`은 3초가 아니라 0.003초라서 보이자마자 사라집니다. 단위는 ms이므로 3초는 `3000`입니다.

#### ❌ ③ 상태 바의 Label 글자를 바꾸려는데 이름이 없다

`lbl = QLabel('…')`처럼 `self.` 없이 만들면 `__init__`이 끝난 뒤 다른 함수에서 부를 수 없습니다. `self.lblDate = QLabel('…')`로 저장해 두고 `self.lblDate.setText()`로 바꿉니다.

#### ❌ ④ self.statusbar가 없다는 오류가 난다

Designer에서 상태 바를 지운 경우입니다(Main Window를 오른쪽 클릭하면 나오는 메뉴에서 상태 표시줄을 다시 만들 수 있습니다). 코드에서는 `self.statusBar()`를 부르면 상태 바가 없을 때 새로 만들어서 돌려줍니다.

> <b>📌 21장 핵심 정리</b>
>
> - 상태 바의 정보는 temporary(잠깐), normal(왼쪽, 가려질 수 있음), permanent(오른쪽, 항상 보임) 세 가지이다.
> - 잠깐 보일 메시지는 `showMessage(글자, 시간ms)`.
> - Widget은 코드에서 만들어 `addWidget()`(normal), `addPermanentWidget()`(permanent)으로 넣는다.

===================================================== CH 22

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 20장](ch20_menu.md) &nbsp;|&nbsp; [22장 →](ch22_qtoolbar.md)
