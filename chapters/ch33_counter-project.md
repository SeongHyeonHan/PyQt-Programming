[📚 목차](../README.md) &nbsp;|&nbsp; [← 32장](ch32_camera.md) &nbsp;|&nbsp; [34장 →](ch34_summary.md)

# 33장 종합 실습 — 목표 달성 카운터

새로운 Widget이나 함수는 나오지 않고, 2\~10장에서 배운 것만으로 만듭니다.

> <b>🎯 이 장에서 하는 것</b>
>
> - QLabel, QLCDNumber, QProgressBar, Line, QPushButton을 한 창에서 함께 사용
> - 화면 설계 → 시그널/슬롯 설계 → 코드 작성의 순서로 프로그램 만들기
> - 사용자 슬롯과 Qt가 제공하는 슬롯을 섞어 쓰기

## 33.1 만들 프로그램

하루에 물을 10잔 마시는 것을 목표로, 한 잔 마실 때마다 버튼을 눌러 기록하는 프로그램입니다.

- '한 잔 (+1)' 버튼을 누르면 횟수가 1 늘어나고, LCD와 진행 바가 함께 바뀐다.
- 목표(10잔)에 도달하면 축하 메시지가 나오고 '한 잔' 버튼을 더 누를 수 없게 된다.
- '처음부터' 버튼을 누르면 0으로 돌아간다.
- '잠금' 버튼은 toggle 버튼이다. 눌려 있는 동안에는 실수로 값이 바뀌지 않도록 다른 두 버튼을 막는다.

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex19_counter.png" width="261" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex19_counter_b.png" width="261" alt="7번 누른 뒤"><br><sub>7번 누른 뒤</sub></td>
<td align="center" valign="bottom"><img src="../images/ex19_counter_c.png" width="261" alt="10번 — 목표 달성"><br><sub>10번 — 목표 달성</sub></td>
</tr>
</table>

## 33.2 1단계 — 화면 설계

Designer를 열기 전에 어떤 Widget을 어떤 이름으로 놓을지 표로 정리합니다. 이 표가 곧 objectName 목록이 됩니다.

| objectName | 클래스 | 역할 | 쓰인 속성 (배운 곳) |
|---|---|---|---|
| <b>lblTitle</b> | QLabel | 제목 표시 | alignment, styleSheet (5·6장) |
| <b>lcdCount</b> | QLCDNumber | 현재 횟수를 큰 숫자로 표시 | digitCount, segmentStyle (7장) |
| <b>lblGoal</b> | QLabel | '/ 10 잔' 표시 | styleSheet (5장) |
| <b>barCount</b> | QProgressBar | 목표 대비 진행률 표시. <b>횟수를 저장하는 곳</b>으로도 쓴다 | minimum/maximum, value (8장) |
| <b>line</b> | QFrame (Line) | 표시 영역과 버튼 영역을 나누는 선 | frameShape, frameShadow (9장) |
| <b>btnAdd</b> | QPushButton | 횟수 +1 | shortcut, statusTip, enabled (5·10장) |
| <b>btnReset</b> | QPushButton | 0으로 되돌리기 | enabled (5장) |
| <b>btnLock</b> | QPushButton | 잠금 / 잠금 해제 | checkable (10장) |
| <b>lblMsg</b> | QLabel | 안내 메시지 표시 | text, alignment (6장) |

## 33.3 2단계 — 시그널/슬롯 설계

"누가(송신자) 무엇을 했을 때(시그널) 누가 무엇을 하는가(슬롯)"를 정리합니다.

| 송신자 | 시그널 | 슬롯 | 하는 일 |
|---|---|---|---|
| <b>btnAdd</b> | `clicked` | `self.add_count` (사용자 슬롯) | 횟수를 1 올리고 메시지를 바꾼다 |
| <b>btnReset</b> | `clicked` | `self.reset_count` (사용자 슬롯) | 처음 상태로 되돌린다 |
| <b>btnLock</b> | `toggled(bool)` | `self.lock_buttons` (사용자 슬롯) | 눌림 상태에 따라 두 버튼을 막거나 푼다 |
| <b>barCount</b> | `valueChanged(int)` | `self.lcdCount.display` (Qt가 제공하는 슬롯) | 진행 바의 값이 바뀌면 LCD가 그 숫자를 표시한다 |

마지막 줄이 이 프로그램의 요령입니다. 진행 바의 `valueChanged` 시그널은 바뀐 값(정수)을 함께 전달하고, LCD의 `display`는 값을 받아 표시하는 함수입니다. 둘을 바로 연결하면 <b>진행 바의 값만 바꿔도 LCD가 저절로 따라 바뀝니다</b>. 4.3절에서 버튼의 `clicked`를 Label의 `clear`에 바로 연결했던 것과 같은 방식입니다.

## 33.4 3단계 — 화면 구성과 Main.py

🖼️ <b>화면 구성 — ex19_counter / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 340 × 300 · windowTitle: <b>목표 달성 카운터</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| lblTitle | QLabel | text: <b>오늘의 물 마시기</b> · geometry: (20, 15, 300, 35) |
| lcdCount | QLCDNumber | geometry: (20, 65, 140, 60) |
| lblGoal | QLabel | text: <b>/ 10 잔</b> · geometry: (175, 65, 145, 60) |
| barCount | QProgressBar | geometry: (20, 140, 300, 25) |
| line | Line | orientation: Horizontal · geometry: (20, 175, 300, 10) |
| btnAdd | QPushButton | text: <b>한 잔 (+1)</b> · geometry: (20, 195, 120, 40) |
| btnReset | QPushButton | text: <b>처음부터</b> · geometry: (150, 195, 80, 40) |
| btnLock | QPushButton | text: <b>잠금</b> · geometry: (240, 195, 80, 40) |
| lblMsg | QLabel | text: <b>버튼을 눌러 기록을 시작하세요</b> · geometry: (20, 245, 300, 25) |

📄 <b>[ex19_counter / Main.py](../examples/ex19_counter/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import *

GOAL = 10     # 목표 횟수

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

        self.setMinimumSize(340, 300)
        self.setMaximumSize(340, 300)          # 크기를 고정한다

        # ---------- 1. 속성 설정 ----------
        self.lblTitle.setAlignment(Qt.AlignCenter)
        self.lblTitle.setStyleSheet(
            'background-color: navy; color: white; font: bold 13pt;')

        self.lcdCount.setDigitCount(2)
        self.lcdCount.setSegmentStyle(QLCDNumber.Flat)

        self.lblGoal.setText('/ %d 잔' % GOAL)
        self.lblGoal.setStyleSheet('font: 16pt;')

        self.barCount.setRange(0, GOAL)
        self.barCount.setValue(0)

        self.btnAdd.setShortcut('Ctrl+P')
        self.btnAdd.setStatusTip('Ctrl+P 를 눌러도 됩니다')
        self.btnLock.setCheckable(True)        # 눌린 상태가 유지되는 버튼

        self.lblMsg.setAlignment(Qt.AlignCenter)
        self.statusBar()

        # ---------- 2. 시그널/슬롯 연결 ----------
        self.btnAdd.clicked.connect(self.add_count)
        self.btnReset.clicked.connect(self.reset_count)
        self.btnLock.toggled.connect(self.lock_buttons)
        # ProgressBar의 값이 바뀌면 LCD가 그 숫자를 표시한다
        self.barCount.valueChanged.connect(self.lcdCount.display)

    # ---------- 3. 슬롯 ----------
    def add_count(self):
        count = self.barCount.value()
        if count < GOAL:
            count = count + 1
            self.barCount.setValue(count)

        if count == GOAL:
            self.lblMsg.setText('목표 달성! 수고했어요')
            self.lblMsg.setStyleSheet('color: green; font: bold;')
            self.btnAdd.setEnabled(False)
        else:
            self.lblMsg.setText('%d 잔 남았습니다' % (GOAL - count))

    def reset_count(self):
        self.barCount.setValue(0)
        self.lblMsg.setText('버튼을 눌러 기록을 시작하세요')
        self.lblMsg.setStyleSheet('')
        self.btnAdd.setEnabled(not self.btnLock.isChecked())

    def lock_buttons(self, checked):
        # checked 가 True 이면 잠금 상태
        self.btnAdd.setEnabled(not checked and self.barCount.value() < GOAL)
        self.btnReset.setEnabled(not checked)
        if checked:
            self.btnLock.setText('잠금 해제')
        else:
            self.btnLock.setText('잠금')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 33.5 코드 해설

| 줄 | 설명 |
|---|---|
| 5 | 목표 횟수를 `GOAL`이라는 이름으로 맨 위에 정해 두었다. 목표를 바꾸고 싶으면 이 숫자 하나만 고치면 된다. |
| 22\~23 | 최소 크기와 최대 크기를 같은 값으로 주어 창 크기를 고정했다(5장 minimumSize / maximumSize). |
| 26\~28 | 제목 Label. 가운데 정렬하고 styleSheet로 남색 배경, 흰 글자, 굵은 13pt 글꼴을 지정했다. |
| 30\~31 | LCD. 두 자리만 표시하고 Flat 모양으로 했다. 처음에는 0이 표시된다. |
| 33 | `'/ %d 잔' % GOAL` — 문자열의 `%d` 자리에 GOAL의 값(10)이 들어가 `'/ 10 잔'`이 된다. |
| 36\~37 | 진행 바. 범위를 0\~GOAL로 하고 0에서 시작한다. |
| 39\~40 | '한 잔' 버튼. 단축키 Ctrl+P와 상태 바 도움말을 달았다. |
| 41 | '잠금' 버튼. `setCheckable(True)`로 toggle 버튼으로 만들었다. |
| 44 | statusTip이 보이도록 상태 바를 만든다. |
| 47\~51 | 33.3절의 표를 그대로 코드로 옮긴 네 줄. |
| 54\~58 | `add_count`: 진행 바에서 현재 횟수를 읽고, 목표보다 작으면 1을 더해 다시 넣는다. `setValue`가 실행되면 `valueChanged`가 발생해 LCD도 바뀐다. |
| 60\~65 | 목표에 도달했으면 축하 메시지를 초록색 굵은 글자로 표시하고 '한 잔' 버튼을 막는다. 아니면 남은 횟수를 알려 준다. |
| 67\~71 | `reset_count`: 값을 0으로, 메시지와 styleSheet를 처음대로 되돌린다. `setStyleSheet('')`처럼 빈 문자열을 넣으면 꾸밈이 사라진다. '한 잔' 버튼은 잠금 상태가 아닐 때만 다시 쓸 수 있게 한다. |
| 73\~80 | `lock_buttons(self, checked)`: `toggled(bool)`이 전달한 눌림 상태를 `checked`로 받는다(10.4절). 잠금이면 두 버튼을 막고 버튼 글자를 '잠금 해제'로, 풀리면 '잠금'으로 바꾼다. '한 잔' 버튼은 잠금이 아니고 <i>그리고</i> 아직 목표에 도달하지 않았을 때만 쓸 수 있다. |

<p align="center">
<img src="../images/ex19_counter_lock.png" width="340" alt="&#x27;잠금&#x27; 버튼을 눌렀을 때: 버튼이 눌린 모양으로 남고 글자가 &#x27;잠금 해제&#x27;로 바뀌며, 나머지 두 버튼은 흐리게 막힌다.">
<br><sub>'잠금' 버튼을 눌렀을 때: 버튼이 눌린 모양으로 남고 글자가 '잠금 해제'로 바뀌며, 나머지 두 버튼은 흐리게 막힌다.</sub>
</p>

> [!TIP]
> <b>더 알아보기 — 값을 어디에 저장할까?</b>
>
> 이 프로그램은 횟수를 따로 변수에 두지 않고 진행 바의 `value()`를 '진짜 값'으로 삼았습니다. 같은 값을 여러 곳(변수, LCD, 진행 바)에 따로 저장하면 서로 어긋나기 쉽기 때문입니다. 값은 한 곳에만 두고, 나머지는 시그널로 따라오게 하는 것이 실수를 줄이는 방법입니다.

## 33.6 속성도 Designer로 옮겨 보기

Main.py의 26\~43번째 줄은 처음 한 번만 정하면 되는 속성들입니다. 이런 속성은 Designer의 속성 편집기에서 정해도 됩니다.

1. Designer에서 이 예제의 `gui.ui`를 연다.
2. 속성 편집기에서 alignment, styleSheet, digitCount, segmentStyle, maximum, shortcut, statusTip, checkable을 33.2절의 표대로 설정하고 저장한다.
3. Main.py에서 26\~43번째 줄 가운데 Designer에서 정한 줄을 지운다. (`GOAL`을 쓰는 33·36번째 줄은 남겨 둔다.)
4. 실행해서 화면이 전과 같은지 확인한다.

이렇게 하면 Main.py에는 <b>연결과 슬롯만 남습니다</b>. 어느 쪽에 적을지는 선택의 문제입니다. 화면을 보면서 정하는 편이 편한 속성(색, 정렬, 글꼴)은 Designer에서, 프로그램의 값에 따라 달라지는 속성(`GOAL`에 맞춘 범위와 글자)은 코드에서 정하는 것이 보통입니다.

> [!IMPORTANT]
> <b>도전 과제</b>
>
> 1. <b>'−1' 버튼 추가</b> — 잘못 눌렀을 때 한 잔을 취소하는 버튼을 만들어 보세요. 0보다 작아지지 않게 해야 합니다.
> 2. <b>꾹 누르기</b> — '한 잔' 버튼에 `setAutoRepeat(True)`를 주면 어떻게 동작하나요?
> 3. <b>색 바꾸기</b> — 절반(5잔)을 넘으면 `lblMsg`의 글자색이 파란색이 되게 해 보세요.
> 4. <b>그림 넣기</b> — 6장의 방법으로 제목 옆에 `setting.png` 그림을 표시해 보세요.
> 5. <b>목표 바꾸기</b> — `GOAL`을 8로 바꾸고 프로그램이 그대로 동작하는지 확인해 보세요. LCD의 자릿수는 그대로 두어도 될까요?

===================================================== CH 12

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 32장](ch32_camera.md) &nbsp;|&nbsp; [34장 →](ch34_summary.md)
