[📚 목차](../README.md) &nbsp;|&nbsp; [← 8장](ch08_qprogressbar.md) &nbsp;|&nbsp; [10장 →](ch10_qpushbutton.md)

# 9장 Line — 구분선을 그리는 Widget

## 9.1 ① 역할과 사용 목적

Line은 <b>선을 표시하기 위해 사용</b>하는 widget입니다. 화면의 영역을 나누는 가로선·세로선으로, 관련 있는 Widget끼리 묶어 보이게 해서 화면을 읽기 쉽게 만듭니다. 사용자가 누르거나 값을 바꾸는 Widget이 아니라 순수하게 보여 주기 위한 Widget입니다.

> [!TIP]
> <b>더 알아보기 — Line의 실제 클래스는 QFrame입니다</b>
>
> - Designer의 위젯 상자에는 <b>Horizontal Line</b>(가로선)과 <b>Vertical Line</b>(세로선)이라는 이름으로 들어 있고, 객체 탐색기에는 클래스가 `Line`으로 표시됩니다.
> - 이 .ui 파일을 pyuic로 변환해 보면 Line은 `QtWidgets.QFrame` 객체로 만들어지고, frameShape가 `HLine`(가로) 또는 `VLine`(세로)으로 설정됩니다(변환 결과로 확인). 즉 Line은 '선 모양으로 설정한 QFrame'입니다.
> - 따라서 코드에서 선을 만들 때는 `QLine()`이 아니라 `QFrame()`을 씁니다. Qt에 `QLine`이라는 클래스가 따로 있기는 하지만, 그것은 QtCore 모듈에 있는 '두 점을 잇는 선분의 좌표'를 담는 자료형이고 화면에 놓는 Widget이 아닙니다.

## 9.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>orientation</b> | Designer에서 보이는 속성. Horizontal(가로) / Vertical(세로) | Designer에서 정한다 (코드에서는 frameShape) |
| <b>frameShape</b> | 6장 QLabel에서 배운 외곽 형태. 선에서는 `HLine` 또는 `VLine` | `setFrameShape(QFrame.HLine)` |
| <b>frameShadow</b> | 선의 입체감. Plain / Raised / Sunken | `setFrameShadow(QFrame.Sunken)` |
| <b>lineWidth</b> | 선의 두께 (기본값 1) | `setLineWidth(2)` |
| <b>geometry</b> | 5장의 공통 속성. 선의 위치와 길이를 정한다 | `setGeometry(x, y, w, h)` |

## 9.3 ③ 코드 예제

Line은 Designer에서 놓기만 하면 되는 Widget이라 Main.py에 쓸 코드가 없습니다. 아래 예제는 화면 구성표대로 가로선(`line`)과 세로선(`line_2`)을 놓은 뒤, 위 설명이 맞는지 `print`로 확인해 봅니다.

🖼️ <b>화면 구성 — ex16_line / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 150 · windowTitle: <b>Line 연습</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| label | QLabel | text: <b>위쪽 영역</b> · geometry: (20, 20, 51, 20) |
| line | Line | orientation: Horizontal · geometry: (10, 50, 180, 10) |
| label_2 | QLabel | text: <b>아래쪽 영역</b> · geometry: (20, 75, 63, 20) |
| line_2 | Line | orientation: Vertical · geometry: (195, 10, 10, 130) |
| label_3 | QLabel | text: <b>오른쪽 영역</b> · geometry: (215, 20, 63, 20) |

📄 <b>[ex16_line / Main.py](../examples/ex16_line/Main.py)</b>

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

        # Designer의 Line 은 코드에서는 QFrame 객체이다
        print(type(self.line))
        print('가로 선 :', self.line.frameShape() == QFrame.HLine)
        print('세로 선 :', self.line_2.frameShape() == QFrame.VLine)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 9.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 화면 | 가로선은 geometry를 <b>가로로 길고 세로로 얇게</b>(180×10), 세로선은 <b>가로로 얇고 세로로 길게</b>(10×130) 잡는다. 선은 이 사각형의 가운데에 그려진다. Designer에서 Line을 놓으면 frameShadow는 살짝 들어간 것처럼 보이는 `Sunken`이 기본이다. |
| 20 | `type(self.line)`을 출력한다. Designer에서는 Line이었지만 코드에서는 `QFrame` 객체이다. |
| 21\~22 | `frameShape()`로 선의 방향을 읽어 본다. 가로선은 `QFrame.HLine`, 세로선은 `QFrame.VLine`이므로 둘 다 True가 출력된다. |

## 9.5 ⑤ 실행 결과

<p align="center">
<img src="../images/ex16_line.png" width="300" alt="가로선과 세로선이 화면을 세 영역으로 나눈다.">
<br><sub>가로선과 세로선이 화면을 세 영역으로 나눈다.</sub>
</p>

<b>실행 결과 (터미널 출력)</b>

```text
<class 'PyQt5.QtWidgets.QFrame'>
가로 선 : True
세로 선 : True
```

## 9.6 ⑥ 자주 하는 실수

#### ❌ ① 코드에서 QLine()으로 선을 만들려고 한다

앞의 설명대로 화면에 놓는 구분선은 `QFrame`으로 만듭니다.

#### ❌ ② 선이 보이지 않는다

Designer에서 Line이 아니라 Frame을 놓았거나, 코드에서 QFrame을 직접 만들면서 `setFrameShape()`를 빠뜨리면 QFrame은 아무것도 그리지 않습니다(기본값이 NoFrame). 또 가로선인데 geometry의 너비를 너무 작게 주면 점처럼 보입니다. 가로선은 너비를, 세로선은 높이를 길게 줍니다.

> <b>📌 9장 핵심 정리</b>
>
> - Line은 화면을 나누는 구분선이다. Designer에서는 Horizontal Line / Vertical Line을 끌어다 놓는다.
> - 코드에서는 `QFrame`을 만들고 `setFrameShape(QFrame.HLine 또는 QFrame.VLine)`으로 선 모양을 정한다.

===================================================== CH 10

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 8장](ch08_qprogressbar.md) &nbsp;|&nbsp; [10장 →](ch10_qpushbutton.md)
