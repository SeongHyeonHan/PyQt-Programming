[📚 목차](../README.md) &nbsp;|&nbsp; [← 6장](ch06_qlabel.md) &nbsp;|&nbsp; [8장 →](ch08_qprogressbar.md)

# 7장 QLCDNumber — 전자시계처럼 숫자를 보여 주는 Widget

> <b>🎯 이 장에서 배우는 것</b>
>
> - `display()`로 정수·실수·문자열을 표시하는 방법
> - 자릿수, 진법, 글자 모양, 소수점 표시 방법을 바꾸는 속성
> - Designer에서 넣은 소수 초깃값이 정수로 바뀌는 이유와 해결 방법

## 7.1 ① 역할과 사용 목적

QLCDNumber는 <b>LCD에 표시되는 숫자를 표현하는 widget</b>입니다. 전자시계나 계산기의 숫자판처럼 막대(세그먼트) 모양으로 숫자를 그려 줍니다. 점수, 횟수, 시간, 측정값처럼 <i>숫자 하나</i>를 눈에 띄게 보여 주고 싶을 때 씁니다.

- `.display(정수)`, `.display(실수)`, `.display(문자열)` 메서드를 사용하여 숫자를 표시한다.
- 디자인할 때 초깃값으로 소수를 입력해도 → 프로그램을 실행하거나 ui 파일을 다시 열면 정수로 표시된다. `intValue` 속성이 최종 표시되기 때문이다 → 소수 초깃값이 필요하다면 (코드에서) 초기화할 때 표시한다.

## 7.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>digitCount</b> | 표시될 자릿수 | `setDigitCount(8)`, `digitCount()`<br>기본값은 5 |
| <b>mode</b> | Bin(2진수) / Oct(8진수) / Dec(10진수) / Hex(16진수) 표시 | `setMode(QLCDNumber.Hex)`<br>값: `Bin`, `Oct`, `Dec`(기본값), `Hex` |
| <b>segmentStyle</b> | 글자의 모양. Flat / Outline / Filled | `setSegmentStyle(QLCDNumber.Flat)`<br>값: `Outline`, `Filled`(기본값), `Flat` |
| <b>smallDecimalPoint</b> | 소수점 표시 방법. True(두 글자 사이) / False(숫자 한 칸 공간) | `setSmallDecimalPoint(True)` |
| <b>intValue</b> | 디스플레이되는 값과 가장 가까운 정수 값 | `intValue()` |
| <b>value</b> | 디스플레이되는 값 | `value()`, `display(값)` |

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>진법</b> — 수를 적는 방식. 우리가 평소 쓰는 것이 10진수(Dec)이고, 컴퓨터 분야에서는 2진수(Bin), 8진수(Oct), 16진수(Hex)도 씁니다. 10진수 255는 16진수로 FF입니다.
> - <b>세그먼트(segment)</b> — LCD 숫자를 이루는 막대 조각 하나하나.

> [!TIP]
> <b>더 알아보기</b>
>
> - `display()`에 문자열을 넘길 때 표시할 수 있는 글자는 숫자와 일부 기호·글자(`-`, `.`, `:`, 공백, 16진수에 쓰는 A\~F 등)뿐입니다. 한글처럼 표시할 수 없는 글자는 빈칸이 됩니다.
> - 기본값(자릿수 5, 10진수, Filled)은 PyQt 5.15에서 직접 확인한 값입니다.

## 7.3 ③ 코드 예제

"[예제5] QLCDNumber Widget의 속성을 파악해 보자." Designer에서는 아래 표대로 Label 네 개와 LCD 네 개를 놓고, 속성 표의 각 항목은 Main.py에서 코드로 확인합니다.

🖼️ <b>화면 구성 — ex14_lcd / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 420 × 260 · windowTitle: <b>QLCDNumber 연습</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| label | QLabel | text: <b>display(1234)</b> · geometry: (20, 25, 82, 20) |
| lcdInt | QLCDNumber | geometry: (200, 15, 200, 40) |
| label_2 | QLabel | text: <b>display(3.14)</b> · geometry: (20, 75, 78, 20) |
| lcdFloat | QLCDNumber | geometry: (200, 65, 200, 40) |
| label_3 | QLabel | text: <b>Hex 모드, display(255)</b> · geometry: (20, 125, 131, 20) |
| lcdHex | QLCDNumber | geometry: (200, 115, 200, 40) |
| label_4 | QLabel | text: <b>display('12:30:45')</b> · geometry: (20, 175, 110, 20) |
| lcdStr | QLCDNumber | geometry: (200, 165, 200, 40) |

📄 <b>[ex14_lcd / Main.py](../examples/ex14_lcd/Main.py)</b>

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

        # (1) 정수 표시
        self.lcdInt.display(1234)

        # (2) 실수 표시 + smallDecimalPoint
        self.lcdFloat.setSmallDecimalPoint(True)
        self.lcdFloat.display(3.14)

        # (3) 16진수 표시 + Flat 모양
        self.lcdHex.setMode(QLCDNumber.Hex)
        self.lcdHex.setSegmentStyle(QLCDNumber.Flat)
        self.lcdHex.display(255)

        # (4) 문자열 표시 + 자릿수 8칸
        self.lcdStr.setDigitCount(8)
        self.lcdStr.display('12:30:45')

        # 현재 값 읽어 보기
        print('value    :', self.lcdFloat.value())
        print('intValue :', self.lcdFloat.intValue())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 7.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 20 | `display(1234)`로 정수를 표시한다. 왼쪽의 설명용 Label 네 개는 코드에서 쓸 일이 없으므로 objectName을 Designer가 붙여 준 그대로(`label`, `label_2`…) 두었다. |
| 23\~24 | 실수 3.14를 표시한다. `setSmallDecimalPoint(True)`이므로 소수점이 3과 1 <i>사이</i>에 작게 찍힌다. False(기본값)이면 소수점이 숫자 한 칸을 차지한다. |
| 27\~29 | `setMode(QLCDNumber.Hex)`로 16진수 표시로 바꾸고, `setSegmentStyle(QLCDNumber.Flat)`으로 평평한 모양을 골랐다. 255가 FF로 표시된다. |
| 32\~33 | 문자열 `'12:30:45'`는 8글자이므로 `setDigitCount(8)`로 자릿수를 늘린 다음 표시한다. |
| 36\~37 | `value()`는 표시된 값 그대로, `intValue()`는 가장 가까운 정수를 돌려준다. |

## 7.5 ⑤ 실행 결과

<p align="center">
<img src="../images/ex14_lcd.png" width="420" alt="위에서부터: 정수 / 실수(작은 소수점) / 16진수+Flat 모양 / 문자열(8자리)">
<br><sub>위에서부터: 정수 / 실수(작은 소수점) / 16진수+Flat 모양 / 문자열(8자리)</sub>
</p>

<b>실행 결과 (터미널 출력)</b>

```text
value    : 3.14
intValue : 3
```

> [!NOTE]
> <b>생각해 보기 — "초기에 입력한 소수값이 잘 표현이 되는가?"</b>
>
> Designer의 속성 편집기에서 `value`에 3.14를 입력하면 그 순간에는 3.14로 보이지만, 저장되는 것은 `intValue`(가장 가까운 정수 3)입니다. 그래서 프로그램을 실행하거나 ui 파일을 다시 열면 3으로 표시됩니다. 소수를 처음부터 보여 주고 싶으면 예제의 24번째 줄처럼 <b>`setupUi` 다음에 코드에서 `display(3.14)`를 불러 줍니다</b>.

## 7.6 ⑥ 자주 하는 실수

#### ❌ ① Label처럼 setText()를 쓴다

<b>터미널 출력</b>

```text
AttributeError: 'QLCDNumber' object has no attribute 'setText'
```

QLCDNumber에 값을 넣는 함수는 `display()`입니다.

#### ❌ ② 숫자가 제대로 표시되지 않는다

표시할 글자 수가 `digitCount`보다 많은 경우입니다. 기본 자릿수는 5이므로 여섯 자리 이상의 수나 긴 문자열을 표시하려면 먼저 `setDigitCount()`로 자릿수를 늘립니다. 소수점(smallDecimalPoint가 False일 때)과 음수 부호도 한 자리를 차지합니다.

#### ❌ ③ 숫자가 너무 작게 보인다

LCD의 숫자 크기는 글꼴 크기가 아니라 <b>Widget의 크기</b>에 맞춰집니다. `setGeometry`나 `resize`로 Widget을 키우면 숫자도 커집니다. 자릿수를 필요 이상으로 크게 잡아도 숫자가 작아집니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - 23번째 줄을 지우고 실행해서 소수점이 어떻게 달라지는지 보세요.
> - 27번째 줄의 `Hex`를 `Bin`으로 바꾸면 255가 어떻게 표시되나요? (자릿수도 8로 늘려야 합니다.)
> - 28번째 줄의 `Flat`을 `Outline`, `Filled`로 바꿔 모양을 비교해 보세요.

> <b>📌 7장 핵심 정리</b>
>
> - QLCDNumber는 `display(값)`으로 정수·실수·문자열을 LCD 모양으로 표시한다.
> - digitCount(자릿수), mode(진법), segmentStyle(모양), smallDecimalPoint(소수점 방식)를 바꿀 수 있다.
> - 소수 초깃값은 Designer가 아니라 코드에서 `display()`로 넣는다.

===================================================== CH 8

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 6장](ch06_qlabel.md) &nbsp;|&nbsp; [8장 →](ch08_qprogressbar.md)
