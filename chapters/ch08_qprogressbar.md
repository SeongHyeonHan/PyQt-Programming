[📚 목차](../README.md) &nbsp;|&nbsp; [← 7장](ch07_qlcdnumber.md) &nbsp;|&nbsp; [9장 →](ch09_line.md)

# 8장 QProgressBar — 진행률을 보여 주는 Widget

> <b>🎯 이 장에서 배우는 것</b>
>
> - 최솟값·최댓값·현재 값으로 진행률을 표시하는 방법
> - busy(작업 중) 표시, 세로 방향, 반전, 표시 글자(format) 바꾸기
> - 버튼과 함께 써서 값을 올리고 되돌리기

## 8.1 ① 역할과 사용 목적

QProgressBar는 <b>수직, 수평 진행률을 표시해 주는 바</b>입니다. 파일 복사, 내려받기, 설치처럼 시간이 걸리는 일이 "지금 얼마나 되었는지"를 막대의 길이로 보여 줍니다. 볼륨이나 사용량처럼 '전체 중 얼마'를 나타낼 때도 씁니다.

- minimum과 maximum이 (모두) 0일 경우 <b>busy 상태 표시</b>로 활용한다 → 진행 표시가 좌우로 이동한다. 얼마나 걸릴지 모르지만 "일하는 중"임을 알릴 때 쓴다.
- `.setValue()` 메서드를 이용해서 값을 표시한다.

## 8.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>alignment</b> | styleSheet 적용 시 format 문자의 정렬 위치.<br>styleSheet 미적용 시 제대로 동작하지 않음 → 가운데 또는 오른쪽 | `setAlignment(Qt.AlignCenter)` |
| <b>format</b> | ProgressBar의 캡션 → 기본값은 진행률(`%p%`) | `setFormat('%v / %m')` |
| <b>invertedAppearance</b> | 진행률을 반전시켜 보여 줌 | `setInvertedAppearance(True)` |
| <b>maximum / minimum</b> | ProgressBar의 최댓값 / 최솟값 | `setRange(최소, 최대)`<br>`setMinimum()`, `setMaximum()`<br>기본값은 0 / 100 |
| <b>orientation</b> | ProgressBar의 모양. Horizontal / Vertical | `setOrientation(Qt.Vertical)` |
| <b>(value)</b> | `.setValue()` 메서드를 이용해서 값을 표시 | `setValue(값)`, `value()`, `reset()` |

> [!TIP]
> <b>더 알아보기</b>
>
> - <b>format에 쓰는 기호</b> — `%p`는 진행률(퍼센트 숫자), `%v`는 현재 값, `%m`은 전체 단계 수(최댓값 − 최솟값)로 바뀝니다. 기본값 `%p%`는 '진행률 숫자 + % 글자'라는 뜻이어서 `80%`처럼 표시됩니다.
> - <b>진행률 계산</b> — (현재 값 − 최솟값) ÷ (최댓값 − 최솟값). 범위가 0\~10이고 값이 7이면 70%입니다.
> - `setTextVisible(False)`는 글자를 숨깁니다.
> - `reset()`은 막대를 비우고 처음 상태로 되돌립니다. 이때 `value()`는 −1(최솟값보다 1 작은 값)이 됩니다.
> - 값이 바뀔 때마다 `valueChanged` 시그널이 발생합니다. 33장에서 이 시그널을 LCD에 연결합니다.
> - 글자가 표시되는 위치와 모양은 운영체제의 스타일에 따라 다릅니다. (막대 안 가운데에 나오기도 하고, 막대 옆에 나오기도 합니다.)

## 8.3 ③ 코드 예제

"[예제6] QProgressBar와 QLine Widget의 속성을 파악해 보자." 이 예제의 화면에는 minimum과 maximum이 0인 바, 값이 표시된 가로 바, `orientation : vertical`인 세로 바, 그리고 구분선(Line)이 놓여 있습니다. 여기에 값을 바꿔 볼 수 있도록 버튼 두 개를 더했습니다.

🖼️ <b>화면 구성 — ex15_progress / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 400 × 250 · windowTitle: <b>QProgressBar 연습</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| barBusy | QProgressBar | geometry: (20, 20, 260, 25) |
| barNormal | QProgressBar | geometry: (20, 60, 260, 25) |
| barFormat | QProgressBar | geometry: (20, 100, 260, 25) |
| barInverted | QProgressBar | geometry: (20, 140, 260, 25) |
| barVertical | QProgressBar | orientation: Vertical · geometry: (320, 20, 50, 195) |
| line | Line | orientation: Vertical · geometry: (295, 15, 10, 205) |
| btnAdd | QPushButton | text: <b>+10</b> · geometry: (20, 180, 120, 35) |
| btnReset | QPushButton | text: <b>reset</b> · geometry: (160, 180, 120, 35) |

📄 <b>[ex15_progress / Main.py](../examples/ex15_progress/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtCore import Qt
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

        # (1) minimum 과 maximum 이 모두 0 : '작업 중(busy)' 표시
        self.barBusy.setRange(0, 0)

        # (2) 기본 모양 : 0 ~ 100, 진행률(%p%) 표시
        self.barNormal.setRange(0, 100)
        self.barNormal.setValue(80)

        # (3) format : 표시되는 글자 바꾸기 (%v = 현재 값, %m = 최댓값)
        self.barFormat.setRange(0, 10)
        self.barFormat.setValue(7)
        self.barFormat.setFormat('%v / %m 단계')

        # (4) invertedAppearance : 반대쪽(오른쪽)부터 채운다
        self.barInverted.setValue(60)
        self.barInverted.setInvertedAppearance(True)

        # (5) orientation : 세로 방향, 글자는 숨김
        self.barVertical.setOrientation(Qt.Vertical)
        self.barVertical.setTextVisible(False)
        self.barVertical.setValue(40)

        # 버튼을 누르면 (2)번 바의 값을 10씩 올린다
        self.btnAdd.clicked.connect(self.add_value)
        self.btnReset.clicked.connect(self.barNormal.reset)

    def add_value(self):
        value = self.barNormal.value() + 10
        if value > self.barNormal.maximum():
            value = self.barNormal.maximum()
        self.barNormal.setValue(value)
        print('value :', self.barNormal.value())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 8.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 21 | `setRange(0, 0)` — 최솟값과 최댓값이 모두 0이므로 busy 표시가 된다. 실제 화면에서는 막대가 계속 움직인다. |
| 24\~25 | 범위 0\~100, 값 80. 글자는 기본 format에 따라 `80%`. |
| 28\~30 | 범위 0\~10, 값 7. `setFormat('%v / %m 단계')`이므로 `7 / 10 단계`로 표시된다. |
| 33\~34 | `setInvertedAppearance(True)` — 가로 바는 보통 왼쪽부터 차지만, 반전시키면 오른쪽부터 찬다. |
| 37\~39 | `setOrientation(Qt.Vertical)`로 세로 바를 만든다. 아래에서 위로 찬다. |
| 42 | '+10' 버튼의 `clicked`를 사용자 슬롯 `add_value`에 연결한다. |
| 43 | 'reset' 버튼의 `clicked`를 ProgressBar가 원래 가진 슬롯 `reset`에 바로 연결한다(4.3절의 `clear`와 같은 방식). |
| 45\~50 | 현재 값에 10을 더하되, 최댓값을 넘지 않게 한 다음 `setValue()`로 표시한다. |

## 8.5 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex15_progress.png" width="396" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex15_progress_b.png" width="396" alt="&#x27;+10&#x27;을 세 번 누른 뒤"><br><sub>&#x27;+10&#x27;을 세 번 누른 뒤</sub></td>
</tr>
</table>

<p align="center"><sub>두 번째 바가 80% → 90% → 100%로 늘어나고, 100에서 더 늘지 않는다. reset을 누르면 비워진다.</sub></p>

<b>실행 결과 (터미널 출력)</b>

```text
value : 90
value : 100
value : 100
```

## 8.6 ⑥ 자주 하는 실수

#### ❌ ① setValue()를 했는데 막대가 변하지 않는다

범위(minimum\~maximum)를 벗어난 값은 무시됩니다. 예를 들어 범위가 0\~100일 때 `setValue(150)`을 하면 아무 일도 일어나지 않습니다(실행해서 확인). 범위를 먼저 `setRange()`로 정하고, 그 안의 값을 넣습니다. 예제의 46\~48번째 줄처럼 최댓값을 넘지 않게 막아 주면 안전합니다.

#### ❌ ② 막대가 계속 좌우로 움직이기만 한다

minimum과 maximum이 둘 다 0이면 busy 표시가 됩니다. 진행률을 보이려면 `setRange(0, 100)`처럼 서로 다른 값으로 정합니다.

#### ❌ ③ 반복문 안에서 값을 올렸더니 창이 멈춘다

슬롯 안에서 `for` 문과 `time.sleep()`으로 값을 천천히 올리면, 그 함수가 끝날 때까지 이벤트 루프(2장)가 돌지 못해서 화면이 갱신되지 않고 창이 '응답 없음'이 됩니다. 슬롯은 짧게 끝나야 합니다. 시간이 걸리는 일의 진행률을 보여 주는 방법(타이머, 스레드)은 입문 범위를 넘으므로, 지금은 "버튼을 누를 때마다 한 칸씩" 올리는 방식으로 연습합니다.

#### ❌ ④ alignment를 바꿨는데 글자 위치가 그대로다

styleSheet를 적용하지 않은 상태에서는 alignment가 제대로 동작하지 않을 수 있습니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - 30번째 줄의 format을 `'%p% 완료'`로 바꿔 보세요.
> - '−10' 버튼을 추가하고, 값이 최솟값 아래로 내려가지 않게 해 보세요.
> - '+10' 버튼을 누르면 세로 바(`barVertical`)도 함께 올라가게 해 보세요.

> <b>📌 8장 핵심 정리</b>
>
> - QProgressBar는 `setRange(최소, 최대)`로 범위를, `setValue(값)`으로 현재 값을 정한다.
> - 최소와 최대가 모두 0이면 busy 표시가 된다.
> - format의 `%p`·`%v`·`%m`으로 표시 글자를 바꾸고, orientation으로 가로/세로를 정한다.

===================================================== CH 9

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 7장](ch07_qlcdnumber.md) &nbsp;|&nbsp; [9장 →](ch09_line.md)
