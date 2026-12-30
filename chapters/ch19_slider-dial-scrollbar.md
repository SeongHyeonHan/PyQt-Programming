[📚 목차](../README.md) &nbsp;|&nbsp; [← 18장](ch18_qspinbox.md) &nbsp;|&nbsp; [20장 →](ch20_menu.md)

# 19장 QSlider, QDial, QScrollBar — 밀거나 돌려서 값 고르기

> <b>🎯 이 장에서 배우는 것</b>
>
> - 세 가지 slide widget의 공통 속성과 시그널
> - Widget이 제공하는 시그널과 슬롯을 직접 연결하기
> - R, G, B 값으로 색을 섞는 프로그램 만들기

## 19.1 ① 역할과 사용 목적

<b>정해진 값 범위만을 선택할 수 있도록 하는 slide widget</b>입니다. 손잡이를 밀거나 돌려서 범위 안의 정수 값 하나를 고릅니다. 볼륨, 밝기, 확대 비율처럼 정확한 숫자보다 '대략 이 정도'를 빠르게 고를 때 알맞습니다.

| Widget | 모양과 쓰임 |
|---|---|
| <b>QSlider</b> | 막대 위의 손잡이를 좌우(또는 상하)로 민다. |
| <b>QDial</b> | QSlider를 원형으로 표시. 오디오의 볼륨 손잡이처럼 돌린다. |
| <b>QScrollBar</b> | 양 끝에 화살표가 있는 스크롤 막대. QScrollBar나 QSlider도 (QDial과) 유사함. |

세 Widget은 모두 같은 부모 클래스(QAbstractSlider)에서 나왔기 때문에 속성·시그널·함수가 같습니다. 하나를 배우면 나머지도 그대로 쓸 수 있습니다.

## 19.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>minimum, maximum</b> | slide의 최소/최대 값 | `setRange(최소, 최대)`<br>기본값은 0 / 99 |
| <b>singleStep</b> | 키보드의 화살표 키를 눌러 이동 시 변경 값 | `setSingleStep(1)` (기본값 1) |
| <b>pageStep</b> | 키보드의 PageUp/PageDown을 눌러 이동 시 변경 값 | `setPageStep(10)` (기본값 10) |
| <b>value</b> | 초기에 보여 줄 값 | `setValue(값)`, `value()` |
| <b>tracking</b> | enable: 슬라이드 드래그 시 valueChanged 시그널 연속 발생 | `setTracking(False)` (기본값 True) |
| <b>orientation</b> | QSlider, QScrollBar의 방향 | `QSlider(Qt.Horizontal)`<br>`setOrientation(Qt.Vertical)` |
| <b>notchesVisible</b> | QDial 둘레의 눈금 표시 여부 | `setNotchesVisible(True)` |

| 시그널 | 내용 |
|---|---|
| <b>actionTriggered(action)</b> | 슬라이더 조작 시 발생 → single step 증감, page step 증감 … |
| <b>valueChanged(int)</b> | 슬라이더 값 변경 시 발생 |

tracking을 끄면 손잡이를 끄는 동안에는 `valueChanged`가 발생하지 않고 마우스를 놓을 때 한 번만 발생합니다. 값이 바뀔 때마다 하는 일이 무거울 때 씁니다.

## 19.3 ③ 코드 예제 1 — 값을 LCD에 표시하기

"[예제 5] QSlider와 QDial의 값을 QLcdDisplay에 표시하라." 수평 슬라이더, 수직 슬라이더, Dial의 값을 각각 LCD(7장)에 표시합니다.

<b>widget이 제공하는 시그널과 슬롯을 직접 연결해 주면 편리함.</b> Designer의 시그널/슬롯 편집 모드에서 슬라이더를 LCD로 끌면 '연결 설정' 창이 뜹니다. 왼쪽(Hslider, QSlider)에서 `valueChanged(int)`를, 오른쪽(lcdH, QLCDNumber)에서 `display(int)`를 고르면 코드 한 줄 없이 완성됩니다. 4.3절에서 버튼의 `clicked`를 Label의 `clear`에 연결한 것과 같은 방법입니다.

🖼️ <b>화면 구성 — ex36_slider_lcd / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 360 × 260 · windowTitle: <b>Slider와 Dial의 값 표시</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| gridLayout | 격자 Layout |   |
| └&nbsp;Hslider | QSlider | 0행 0열 (2열 병합) · orientation: Horizontal |
| └&nbsp;lcdH | QLCDNumber | 0행 2열 |
| └&nbsp;Vslider | QSlider | 1행 0열 · orientation: Vertical |
| └&nbsp;dial | QDial | 1행 1열 |
| └&nbsp;lcdDial | QLCDNumber | 1행 2열 |
| └&nbsp;lcdV | QLCDNumber | 2행 0열 |

📄 <b>[ex36_slider_lcd / Main.py](../examples/ex36_slider_lcd/Main.py)</b>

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

        self.dial.setNotchesVisible(True)          # 눈금 표시
        for widget in (self.Hslider, self.Vslider, self.dial):
            widget.setRange(0, 99)                 # minimum, maximum

        for lcd in (self.lcdH, self.lcdV, self.lcdDial):
            lcd.setDigitCount(2)
            lcd.setMinimumSize(60, 35)

        # widget 이 제공하는 시그널과 슬롯을 직접 연결한다
        self.Hslider.valueChanged.connect(self.lcdH.display)
        self.Vslider.valueChanged.connect(self.lcdV.display)
        self.dial.valueChanged.connect(self.lcdDial.display)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 19 | Dial에 눈금을 표시한다. 슬라이더의 방향은 Designer에서 Horizontal Slider / Vertical Slider를 골라 놓을 때 정해진다(구성표의 orientation). |
| 20\~21 | 세 Widget에 같은 범위 0\~99를 준다. 클래스는 달라도 `setRange`가 똑같이 동작한다. |
| 23\~25 | LCD 세 개. 두 자리만 표시하고 너무 작아지지 않도록 최소 크기를 준다. |
| 28\~30 | <b>직접 연결.</b> `valueChanged(int)`가 전달하는 정수를 LCD의 `display`가 그대로 받아 표시한다. 슬롯 함수를 하나도 만들지 않았다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex36_slider_lcd.png" width="360" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex36_slider_lcd_b.png" width="360" alt="수평 25 · 수직 60 · Dial 80으로 움직인 뒤"><br><sub>수평 25 · 수직 60 · Dial 80으로 움직인 뒤</sub></td>
</tr>
</table>

<p align="center"><sub>가운데 LCD는 Layout이 준 넓은 칸을 차지해 숫자가 크게 보인다. LCD의 숫자 크기는 Widget 크기에 따른다(7.6절).</sub></p>

## 19.4 코드 예제 2 — R, G, B 색상 혼합

"[예제6] R, G, B 색상 혼합 프로그램을 작성하라."

- QSlider, QDial, QScrollBar 중 하나를 활용하라
- Widget으로부터 R, G, B 값을 획득하여 label의 배경색 및 글자색을 변경한다
- stylesheet 속성으로 색 변경 → 글자 색은 배경색의 반전 색 사용 (배경색 ^255)

```python
back_color = f'rgb({ 적색값 }, { 녹색값 }, { 파랑값 });'
fore_color = f'rgb({ 적색값^255 }, { 녹색값^255 }, { 파랑값^255 });'
lbl.setStyleSheet(f'background-color: { back_color };color: { fore_color }')
```

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>R, G, B</b> — 빛의 삼원색인 빨강(Red), 초록(Green), 파랑(Blue). 각각 0\~255의 세기로 섞어 모든 색을 만듭니다. (0, 0, 0)은 검정, (255, 255, 255)는 흰색입니다(5.6절의 `rgb()` 표기).
> - <b>`^` 연산자</b> — 두 수를 2진수로 놓고 자리마다 '서로 다르면 1'을 만드는 XOR 연산. 0\~255 범위의 값에 `^ 255`를 하면 `255 − 값`과 같아져서 반대쪽 세기가 됩니다(0 → 255, 200 → 55). 그래서 배경색의 반전 색이 되어 글자가 잘 보입니다.

이 예제의 화면은 Dial 세 개와 LCD 세 개, 그리고 색과 `rgb(…)` 글자를 보여 주는 Label로 되어 있습니다.

🖼️ <b>화면 구성 — ex37_rgb / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 360 × 280 · windowTitle: <b>R, G, B 색상 혼합</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;gridLayout | 격자 Layout |   |
| │&nbsp;└&nbsp;label | QLabel | 0행 0열 · text: <b>R</b> · alignment: AlignCenter |
| │&nbsp;└&nbsp;dialR | QDial | 1행 0열 |
| │&nbsp;└&nbsp;lcdR | QLCDNumber | 2행 0열 |
| │&nbsp;└&nbsp;label_2 | QLabel | 0행 1열 · text: <b>G</b> · alignment: AlignCenter |
| │&nbsp;└&nbsp;dialG | QDial | 1행 1열 |
| │&nbsp;└&nbsp;lcdG | QLCDNumber | 2행 1열 |
| │&nbsp;└&nbsp;label_3 | QLabel | 0행 2열 · text: <b>B</b> · alignment: AlignCenter |
| │&nbsp;└&nbsp;dialB | QDial | 1행 2열 |
| │&nbsp;└&nbsp;lcdB | QLCDNumber | 2행 2열 |
| └&nbsp;lblColor | QLabel | text: <b>rgb(0, 0, 0)</b> · alignment: AlignCenter |

📄 <b>[ex37_rgb / Main.py](../examples/ex37_rgb/Main.py)</b>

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

        dials = [self.dialR, self.dialG, self.dialB]
        lcds = [self.lcdR, self.lcdG, self.lcdB]
        for col in range(3):
            dials[col].setRange(0, 255)            # 색의 값은 0 ~ 255
            dials[col].setNotchesVisible(True)
            lcds[col].setDigitCount(3)
            lcds[col].setMinimumHeight(35)
            # Dial 의 값 -> LCD 표시 (직접 연결)
            dials[col].valueChanged.connect(lcds[col].display)
            # Dial 의 값 -> 색 바꾸기 (사용자 슬롯)
            dials[col].valueChanged.connect(self.change_color)

        self.lblColor.setAlignment(Qt.AlignCenter)
        self.lblColor.setMinimumHeight(45)
        self.change_color()                        # 처음 색을 표시한다

    def change_color(self):
        r = self.dialR.value()
        g = self.dialG.value()
        b = self.dialB.value()
        back_color = f'rgb({r}, {g}, {b})'
        fore_color = f'rgb({r ^ 255}, {g ^ 255}, {b ^ 255})'   # 반전 색
        self.lblColor.setStyleSheet(
            f'background-color: {back_color}; color: {fore_color};')
        self.lblColor.setText(back_color)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 20\~21 | 같은 일을 세 번 반복하기 위해 Dial과 LCD를 각각 리스트에 담는다. |
| 22\~26 | `col`이 0, 1, 2로 바뀌며 R, G, B를 차례로 설정한다. Dial의 범위를 0\~255로 하고 눈금을 표시하며, LCD는 세 자리로 한다. |
| 28 | Dial의 값을 LCD에 직접 연결(예제 5와 같다). |
| 30 | 같은 시그널을 사용자 슬롯에도 연결한다. <b>시그널 하나에 슬롯 둘</b>(4.5절). 세 Dial이 모두 같은 슬롯 `change_color`에 연결되므로 <b>시그널 셋에 슬롯 하나</b>이기도 하다. |
| 34 | 처음 색(검정)을 표시하기 위해 슬롯을 한 번 직접 부른다. |
| 36\~39 | 어느 Dial이 바뀌었든 상관없이 세 Dial의 현재 값을 모두 읽는다. 그래서 슬롯이 시그널의 값을 받을 필요가 없다. |
| 40\~41 | f-문자열로 `rgb(255, 200, 40)` 같은 색 표기를 만든다. 글자색은 각 값에 `^ 255`를 한 반전 색이다. |
| 42\~44 | styleSheet로 Label의 배경색과 글자색을 바꾸고, 색 표기를 글자로 보여 준다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex37_rgb.png" width="360" alt="처음 화면 (검정 배경 · 흰 글자)"><br><sub>처음 화면 (검정 배경 · 흰 글자)</sub></td>
<td align="center" valign="bottom"><img src="../images/ex37_rgb_b.png" width="360" alt="R 255 · G 200 · B 40 으로 돌린 뒤"><br><sub>R 255 · G 200 · B 40 으로 돌린 뒤</sub></td>
</tr>
</table>

<p align="center"><sub>실제 화면에서는 오른쪽 Label이 노란색 배경에 파란색 글자로 보인다.</sub></p>

<b>실행 결과 (터미널 출력)</b>

```text
background-color: rgb(255, 200, 40); color: rgb(0, 55, 215);
```

위 출력은 오른쪽 화면일 때 Label에 적용된 styleSheet입니다. 배경이 (255, 200, 40)이면 글자색은 (0, 55, 215)가 됩니다.

## 19.5 ⑥ 자주 하는 실수

#### ❌ ① 값이 99까지만 올라간다

기본 범위가 0\~99입니다. 색처럼 0\~255가 필요하면 `setRange(0, 255)`를 합니다. LCD에 표시한다면 자릿수(`setDigitCount`)도 맞춥니다.

#### ❌ ② 소수 값을 고르게 하고 싶다

slide widget의 값은 정수뿐입니다. 0.0\~1.0을 0.01 단위로 고르게 하려면 범위를 0\~100으로 하고, 읽은 값을 100으로 나누어 씁니다.

#### ❌ ③ styleSheet 문자열의 중괄호에서 오류가 난다

f-문자열 안에서 `{ }`는 값을 끼워 넣는 자리입니다. 변수 이름의 철자가 틀리면 `NameError`가 납니다. 또 문자열 앞의 `f`를 빠뜨리면 `{r}`이 글자 그대로 들어가 styleSheet가 적용되지 않습니다.

#### ❌ ④ 수직 슬라이더의 방향이 예상과 다르다

수직 QSlider는 <b>아래가 최솟값, 위가 최댓값</b>입니다. QScrollBar는 반대로 위가 최솟값입니다. 직접 움직여 확인하고 사용합니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - `ex36`의 화면에서 Horizontal Slider를 지우고 그 자리에 Horizontal Scroll Bar를 놓은 뒤 objectName을 똑같이 `Hslider`로 해 보세요. Main.py에서 고칠 곳이 있나요?
> - `ex36`에서 수평 슬라이더를 움직이면 Dial도 같이 돌게 해 보세요. (힌트: `valueChanged`를 `self.dial.setValue`에 연결)
> - `ex37`의 Dial을 QSlider로 바꿔 보세요.
> - `ex37`에 18장의 QSpinBox를 추가해, 숫자를 직접 입력해도 Dial이 따라 움직이게 해 보세요.

> <b>📌 19장 핵심 정리</b>
>
> - QSlider, QDial, QScrollBar는 범위 안의 정수 하나를 고르는 Widget이며 속성과 시그널이 같다.
> - `setRange`로 범위를 정하고 `value()`로 읽는다. 값이 바뀌면 `valueChanged(int)`가 발생한다.
> - 값을 전달하는 시그널은 값을 받는 슬롯(`display`, `setValue` 등)에 직접 연결할 수 있다.

===================================================== CH 20

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 18장](ch18_qspinbox.md) &nbsp;|&nbsp; [20장 →](ch20_menu.md)
