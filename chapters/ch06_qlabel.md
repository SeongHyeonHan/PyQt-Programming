[📚 목차](../README.md) &nbsp;|&nbsp; [← 5장](ch05_qwidget-stylesheet.md) &nbsp;|&nbsp; [7장 →](ch07_qlcdnumber.md)

# 6장 QLabel — 글자와 그림을 보여 주는 Widget

> <b>🎯 이 장에서 배우는 것</b>
>
> - QLabel의 속성 10가지와 그 속성을 바꾸는 함수
> - QPixmap으로 Label에 그림을 넣는 방법
> - Resource File(.qrc)을 만들어 그림을 프로그램에 포함시키는 방법
> - styleSheet로 Label에 그림과 글자를 함께 표시하는 방법

## 6.1 ① 역할과 사용 목적

QLabel은 <b>수정 불가능한 text나 image의 표시에 사용하는 widget</b>입니다. 여기서 '수정 불가능'은 <i>사용자가</i> 화면에서 직접 고칠 수 없다는 뜻입니다. 프로그램(코드)에서는 `setText()`로 언제든 바꿀 수 있습니다. 안내 문구, 계산 결과, 사진이나 아이콘을 보여 줄 때 씁니다.

다른 widget에 단축키로 focus를 이동시키는 경우에도 사용합니다(buddy 속성). 예를 들어 '이름(N)'이라는 Label 옆에 입력 칸이 있을 때, <kbd>Alt</kbd>+<kbd>N</kbd>을 누르면 그 입력 칸으로 포커스가 가게 하는 기능입니다. 입력 Widget을 배운 뒤에 쓰게 되므로 지금은 이런 기능이 있다는 것만 알아 둡니다.

## 6.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>alignment</b> | 캡션의 정렬 방식 | `setAlignment(Qt.AlignCenter)` |
| <b>frameShape</b> | label의 외곽 형태 결정 | `setFrameShape(QFrame.Box)` |
| <b>frameShadow</b> | 외곽선의 입체감. 기본은 frameShape: NoFrame, frameShadow: Plain | `setFrameShadow(QFrame.Raised)` |
| <b>indent</b> | 정렬 방식에 따른 label의 외곽선으로부터 caption까지의 간격 | `setIndent(10)` |
| <b>openExternalLinks</b> | 캡션이 http 링크일 경우 클릭 시 외부 브라우저로 연결 | `setOpenExternalLinks(True)` |
| <b>pixmap</b> | label에 그림 파일 삽입 | `setPixmap(QPixmap객체)` |
| <b>scaledContents</b> | 그림 파일 사용 시 그림을 label 크기에 맞게 늘릴지 여부 | `setScaledContents(True)` |
| <b>text</b> | label에 쓰여질 caption | `setText('글자')`, `text()`, `clear()` |
| <b>textFormat</b> | RichText : Html 문법 지원 | `setTextFormat(Qt.RichText)` |
| <b>wordWrap</b> | 캡션에 줄 바꿈 허용 → 크기에 맞춰 자동 줄 바꿈 혹은 '\\n' 사용 | `setWordWrap(True)` |

속성 이름은 끝에 s가 붙은 `openExternalLinks`입니다. 함수 이름도 `setOpenExternalLinks`입니다.

> [!TIP]
> <b>더 알아보기 — 속성에 넣는 값들</b>
>
> | 속성 | 넣을 수 있는 값 |
> |---|---|
> | <b>alignment</b> | 가로: `Qt.AlignLeft`, `Qt.AlignHCenter`, `Qt.AlignRight` / 세로: `Qt.AlignTop`, `Qt.AlignVCenter`, `Qt.AlignBottom` / 가로·세로 모두 가운데: `Qt.AlignCenter`. 가로와 세로를 함께 정할 때는 `Qt.AlignRight \| Qt.AlignVCenter`처럼 `\|`로 묶는다. 기본값은 왼쪽 + 세로 가운데. |
> | <b>frameShape</b> | `QFrame.NoFrame`(없음, 기본값), `QFrame.Box`(상자), `QFrame.Panel`, `QFrame.StyledPanel`, `QFrame.HLine`(가로선), `QFrame.VLine`(세로선) |
> | <b>frameShadow</b> | `QFrame.Plain`(평면, 기본값), `QFrame.Raised`(튀어나온 모양), `QFrame.Sunken`(들어간 모양) |
> | <b>textFormat</b> | `Qt.PlainText`(글자 그대로), `Qt.RichText`(HTML 문법 해석), `Qt.AutoText`(자동 판단, 기본값) |
>
> `Qt.…`로 시작하는 값은 `from PyQt5.QtCore import Qt`를, `QFrame.…`으로 시작하는 값은 QtWidgets에서 `QFrame`을 import해야 쓸 수 있습니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>RichText / HTML</b> — 글자에 굵게·기울임·링크 같은 서식을 넣는 방법. `<b>굵게</b>`, `<i>기울임</i>`, `<a href="주소">링크</a>`처럼 꺾쇠 표시(태그)로 감쌉니다.
> - <b>'\\n'</b> — 문자열 안에서 '줄 바꿈'을 뜻하는 특수 문자.

## 6.3 ③ 코드 예제 — QLabel의 속성 연습

"[예제1] Label의 여러 가지 속성을 변경하면서 속성을 이해하라." Label 네 개를 놓고 아래 표의 속성을 바꿔 봅니다.

| Label | 설정할 속성 |
|---|---|
| <b>첫 번째</b> | text : `<b>textFormat</b> <i>RichText</i>` / textFormat : PlainText, RichText를 바꿔 가며 비교 |
| <b>두 번째</b> | frameShape : Box / frameShadow : Raised / styleSheet : `font: 16pt "HY궁서B";` |
| <b>세 번째</b> | text : Word\\nWrap (강제 줄 바꿈 문자 삽입) / wordWrap : True (공백 기준으로 줄 바꿈됨) / styleSheet : `background-color: rgb(0,0,0); color: rgb(255, 255, 127);` / indent : 10 |
| <b>네 번째</b> | openExternalLinks : True → 클릭 시 브라우저로 해당 링크 연결 |

서식 있는 텍스트 편집기: widget 오른쪽 클릭 → '서식 있는 텍스트 바꾸기…'를 선택하면 워드 프로그램처럼 굵게·색·링크를 넣을 수 있고, 그 결과가 HTML로 `text` 속성에 들어갑니다.

Designer에서는 Label 다섯 개를 놓기만 하고(아래 표), 위 표의 속성은 Main.py에서 코드로 정했습니다. Designer의 속성 편집기에서 정해도 결과는 같고, 코드로 적어 두면 어떤 속성을 바꿨는지 한눈에 보입니다. RichText와 PlainText의 차이가 한눈에 보이도록 첫 번째 Label은 두 개로 나누었습니다.

🖼️ <b>화면 구성 — ex10_label_props / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 300 · windowTitle: <b>QLabel 속성 연습</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| lblRich | QLabel | geometry: (20, 15, 260, 25) |
| lblPlain | QLabel | geometry: (20, 45, 260, 25) |
| lblFrame | QLabel | text: <b>궁서체</b> · geometry: (20, 85, 140, 45) |
| lblWrap | QLabel | geometry: (20, 145, 90, 55) |
| lblLink | QLabel | geometry: (20, 215, 260, 25) |

📄 <b>[ex10_label_props / Main.py](../examples/ex10_label_props/Main.py)</b>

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

        # (1) textFormat : 같은 글자를 RichText / PlainText 로 표시
        self.lblRich.setTextFormat(Qt.RichText)
        self.lblRich.setText('<b>textFormat</b> <i>RichText</i>')

        self.lblPlain.setTextFormat(Qt.PlainText)
        self.lblPlain.setText('<b>textFormat</b> <i>RichText</i>')

        # (2) frameShape / frameShadow / styleSheet(글꼴)
        self.lblFrame.setFrameShape(QFrame.Box)
        self.lblFrame.setFrameShadow(QFrame.Raised)
        self.lblFrame.setAlignment(Qt.AlignCenter)
        self.lblFrame.setStyleSheet('font: 16pt "HY궁서B";')

        # (3) 줄 바꿈 / 색 / indent
        self.lblWrap.setText('Word\nWrap')
        self.lblWrap.setWordWrap(True)
        self.lblWrap.setIndent(10)
        self.lblWrap.setStyleSheet(
            'background-color: rgb(0, 0, 0); color: rgb(255, 255, 127);')

        # (4) openExternalLinks : 클릭하면 웹 브라우저가 열린다
        self.lblLink.setText(
            '<a href="https://www.riverbankcomputing.com/software/pyqt/">'
            'PyQt 홈페이지 연결</a>')
        self.lblLink.setOpenExternalLinks(True)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 6.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 2 | `Qt`(정렬·글자 형식 값)를 import한다. `QFrame`(외곽선 값)은 3번째 줄의 `from PyQt5.QtWidgets import *`에 들어 있다. |
| 21\~22 | `setTextFormat(Qt.RichText)`이므로 `<b>`, `<i>`가 서식으로 해석되어 <b>textFormat</b>은 굵게, <i>RichText</i>는 기울여서 표시된다. |
| 24\~25 | 똑같은 글자지만 `Qt.PlainText`이므로 꺾쇠 표시까지 글자 그대로 보인다. |
| 28\~31 | 상자 모양(`QFrame.Box`)의 튀어나온(`QFrame.Raised`) 외곽선을 그리고, 글자를 가운데 정렬하고, styleSheet로 글꼴 크기와 이름을 정했다. 지정한 글꼴이 컴퓨터에 없으면 기본 글꼴로 표시된다. |
| 34 | `'Word\nWrap'`의 `\n` 자리에서 줄이 바뀐다. |
| 35 | `setWordWrap(True)` — 글자가 Label의 너비보다 길면 공백을 기준으로 자동으로 줄을 바꾼다. |
| 36 | `setIndent(10)` — 외곽에서 글자까지 10 pixel을 띄운다. indent가 없으면 글자가 검은 배경의 왼쪽 가장자리에 딱 붙어서 표시된다(5장 예제의 남색 Label이 그 모습이다). |
| 37\~38 | 검은 배경에 연노란 글자. 긴 문자열은 괄호 안에서 줄을 나누어 써도 된다. |
| 41\~44 | `<a href="주소">글자</a>`는 링크를 만드는 HTML이다. `setOpenExternalLinks(True)`를 해야 클릭했을 때 웹 브라우저가 열린다. |

## 6.5 ⑤ 실행 결과

<p align="center">
<img src="../images/ex10_label_props.png" width="300" alt="위에서부터: RichText, PlainText, 외곽선+글꼴, 줄 바꿈+색+indent, 링크. 맨 아래 밑줄이 그어진 링크를 클릭하면 웹 브라우저가 열린다.">
<br><sub>위에서부터: RichText, PlainText, 외곽선+글꼴, 줄 바꿈+색+indent, 링크. 맨 아래 밑줄이 그어진 링크를 클릭하면 웹 브라우저가 열린다.</sub>
</p>

## 6.6 QPixmap으로 그림 넣기

Label에 그림을 넣는 방법은 두 가지입니다.

### 1. QLabel의 pixmap 속성에서 직접 추가 (Designer)

- 속성 창 `pixmap`의 아래 방향 화살표를 누르면 popup 메뉴(리소스 선택…, 파일 선택…)가 나타난다.
- 속성 창에서 '파일 선택'으로 추가하거나 코드에서 추가한다.
- 파일 선택으로 그림을 지정하면, 프로그램을 실행할 때도 <b>해당 위치에 이미지가 존재해야 한다</b>.

### 2. 코드에서 추가 — QPixmap 클래스 사용

- PyQt5.QtGui를 import해야 한다 → `from PyQt5.QtGui import *`
- QPixmap 클래스는 이미지를 화면에 표시하거나 조작할 때 사용한다 → 자체 widget이 없다. 즉 QPixmap은 '그림 데이터'일 뿐이고, 화면에 보이려면 Label 같은 Widget에 담아야 한다.
- BMP, GIF, JPG, JPEG, PNG 등을 지원한다.
- QPixmap 객체 생성 → `QPixmap('그림 파일 경로')`
- label의 `.setPixmap(QPixmap객체)`를 사용하여 label에 표시한다.

| QPixmap의 함수 | 설명 |
|---|---|
| <b>`.scaled(w, h)`</b> | 이미지 크기 조정 |
| <b>`.scaledToWidth(w)`<br>`.scaledToHeight(h)`</b> | 가로 크기와 세로 크기 조절, 비율은 유지 |
| <b>`.size()`</b> | QPixmap이 가지고 있는 이미지의 크기를 QSize 형식으로 반환 |
| <b>`.isNull()`</b> | 그림을 읽지 못했으면 True. 파일 경로가 틀렸는지 확인할 때 쓴다. |

#### 준비 — 실습용 그림 파일

예제 폴더 안에 `images` 폴더를 만들고 `setting.png`, `pattern.png`, `border.png` 세 그림을 넣습니다. 함께 드리는 예제 파일에는 그림이 이미 들어 있습니다. 가지고 있는 PNG 그림의 이름을 바꿔 넣어도 되고, 부록 A의 `make_images.py`를 실행해 만들어진 `images` 폴더를 복사해 넣어도 됩니다.

```text
pyqt_study/               ← 실습 폴더
 └─ ex11_pixmap/           ← 예제 폴더
     ├─ Main.py
     ├─ gui.ui
     └─ images/
         ├─ setting.png   (64 x 64 톱니바퀴)
         ├─ pattern.png   (16 x 16 무늬)
         └─ border.png    (48 x 48 분홍 테두리)
```

#### 예제 2 — label에 이미지를 추가하여 보자

Label에 그림을 넣는 방법은 두 가지입니다. Designer의 속성 창에서 pixmap 속성에 이미지를 선택하거나, 코드에서 QPixmap 객체를 만들어 넣습니다. 코드로 넣을 때의 핵심은 다음 세 줄입니다.

```python
pixmap = QPixmap('../images/setting.png')    # QPixmap 객체 생성
self.label_3.setPixmap(pixmap)
self.label_3.resize(pixmap.size())            # label을 이미지 크기에 맞춤
```

아래는 전체 Main.py입니다. Designer에서는 빈 Label 세 개만 놓고, 차이를 비교하기 쉽도록 세 Label의 그림을 모두 코드에서 넣었습니다.

🖼️ <b>화면 구성 — ex11_pixmap / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 420 × 190 · windowTitle: <b>QPixmap 활용</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| label_3 | QLabel | geometry: (20, 20, 64, 64) |
| label | QLabel | geometry: (110, 20, 120, 120) |
| label_2 | QLabel | geometry: (250, 20, 150, 120) |

📄 <b>[ex11_pixmap / Main.py](../examples/ex11_pixmap/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtGui import QPixmap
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

        pixmap = QPixmap('images/setting.png')   # QPixmap 객체 생성
        if pixmap.isNull():                      # 파일을 못 읽었는지 확인
            print('그림 파일을 찾을 수 없습니다.')
        print('그림 크기 :', pixmap.size())

        # (1) Label을 그림 크기에 맞춘다
        self.label_3.setFrameShape(QFrame.Box)       # 크기 확인용 외곽선
        self.label_3.setPixmap(pixmap)
        self.label_3.resize(pixmap.size())

        # (2) scaledContents = False : 그림은 원래 크기 그대로
        self.label.setFrameShape(QFrame.Box)
        self.label.setPixmap(pixmap)

        # (3) scaledContents = True : 그림을 Label 크기에 맞게 늘린다
        self.label_2.setFrameShape(QFrame.Box)
        self.label_2.setPixmap(pixmap)
        self.label_2.setScaledContents(True)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 2 | `QPixmap`은 QtWidgets가 아니라 <b>QtGui</b> 모듈에 있다. |
| 20\~23 | `'images/setting.png'`는 Main.py가 있는 폴더 안의 images 폴더를 뜻하는 상대 경로이다. QPixmap 객체를 만든다. 파일을 못 찾아도 오류가 나지 않고 '빈 그림'이 만들어지므로 `isNull()`로 확인한다. `size()`는 그림의 크기를 돌려준다. |
| 26\~28 | `label_3`: Designer에서 정한 크기와 상관없이, 그림을 넣고 `resize(pixmap.size())`로 Label을 이미지 크기에 맞춘다. 이미지 크기에 맞춰지는 것을 확인하기 위해 외곽선(`QFrame.Box`)을 표시했다. |
| 31\~32 | `label`: Label은 120×120인데 그림은 64×64이다. scaledContents가 기본값(False)이므로 그림은 원래 크기로 표시되고 남는 자리는 비어 있다. |
| 35\~37 | `label_2`: `setScaledContents(True)`. scaledContents가 True이면 이미지를 label 크기에 맞춘다. Label이 150×120이므로 그림이 가로로 더 늘어난다. |

<p align="center">
<img src="../images/ex11_pixmap.png" width="420" alt="왼쪽부터 label_3(그림 크기에 맞춘 Label), label(scaledContents False), label_2(scaledContents True — 그림이 Label에 꽉 차게 늘어남)">
<br><sub>왼쪽부터 label_3(그림 크기에 맞춘 Label), label(scaledContents False), label_2(scaledContents True — 그림이 Label에 꽉 차게 늘어남)</sub>
</p>

<b>실행 결과 (터미널 출력)</b>

```text
그림 크기 : PyQt5.QtCore.QSize(64, 64)
```

#### 크기를 바꾸는 세 함수 비교

🖼️ <b>화면 구성 — ex11b_pixmap_scaled / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 400 × 150 · windowTitle: <b>scaled 연습</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| lbl1 | QLabel | geometry: (20, 20, 120, 60) |
| lbl2 | QLabel | geometry: (160, 20, 100, 100) |
| lbl3 | QLabel | geometry: (280, 20, 32, 32) |

📄 <b>[ex11b_pixmap_scaled / Main.py](../examples/ex11b_pixmap_scaled/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtGui import QPixmap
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

        pixmap = QPixmap('images/setting.png')     # 원본 64 x 64

        self.lbl1.setPixmap(pixmap.scaled(120, 60))     # 비율 무시하고 120 x 60
        self.lbl2.setPixmap(pixmap.scaledToWidth(100))  # 가로 100, 세로는 비율대로
        self.lbl3.setPixmap(pixmap.scaledToHeight(32))  # 세로 32, 가로는 비율대로


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

<p align="center">
<img src="../images/ex11b_pixmap_scaled.png" width="400" alt="왼쪽부터 scaled(120, 60) — 비율이 깨져 납작해짐 / scaledToWidth(100) — 100×100 / scaledToHeight(32) — 32×32">
<br><sub>왼쪽부터 scaled(120, 60) — 비율이 깨져 납작해짐 / scaledToWidth(100) — 100×100 / scaledToHeight(32) — 32×32</sub>
</p>

이 함수들은 원본을 바꾸지 않고 <b>크기가 바뀐 새 QPixmap</b>을 돌려줍니다. 그래서 `pixmap.scaled(120, 60)`의 결과를 바로 `setPixmap()`에 넘겼습니다(22번째 줄). `scaled()`에서 비율을 유지하고 싶으면 `pixmap.scaled(120, 60, Qt.KeepAspectRatio)`처럼 세 번째 인자를 줍니다. 이 경우 120×60 안에 들어가는 가장 큰 크기인 60×60이 됩니다(실행해서 확인).

## 6.7 Resource File 사용

<b>Resource File</b>은 아이콘이나 번역 파일과 같은 리소스를 포함하는 파일입니다.

- 패키징과 배포의 편리함을 위해 사용한다 → xml 형태이고 <b>.qrc</b> 확장자를 가진다.
- Python에서 사용하기 위해서는 .py로 변환이 필요하다.

<b>터미널에 입력</b>

```bash
pyrcc5 res.qrc -o res_rc.py
```

형식: `pyrcc5 리소스_파일명.qrc -o 리소스_파일명_rc.py`

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>리소스(resource)</b> — 프로그램이 사용하는 그림, 아이콘, 소리 같은 재료 파일.
> - <b>패키징 / 배포</b> — 만든 프로그램을 다른 사람이 쓸 수 있게 묶어서 전달하는 일. 그림 파일이 따로 떨어져 있으면 빠뜨리기 쉬운데, 리소스 파일로 만들면 그림이 `res_rc.py`라는 Python 파일 안에 들어가므로 `images` 폴더가 없어도 프로그램이 동작합니다.

#### 리소스 파일 만들기 (Designer의 리소스 탐색기)

Resource 탐색기에서 Resource 파일을 생성하거나 수정할 수 있습니다.

1. 리소스 탐색기의 <b>리소스 편집</b>(연필 아이콘)을 누른다.
2. '리소스 편집' 창 왼쪽 아래의 <b>새로운 리소스 파일 생성</b>을 눌러 리소스 파일 명을 `res.qrc`로 정한다.
3. 오른쪽 아래의 <b>접두사 추가</b>를 눌러 접두사를 `icon`으로 정한다. 접두사는 리소스 파일 내에서 분류를 위한 이름이다.
4. <b>이미지 파일 추가</b>를 눌러 `images/pattern.png`, `images/setting.png`, `images/border.png`를 추가하고 확인을 누른다.

이렇게 만든 `res.qrc` 파일의 내용은 다음과 같습니다. Designer가 없다면 메모장으로 이 내용을 직접 입력해 `res.qrc`로 저장해도 됩니다.

📄 <b>[ex12_resource / res.qrc](../examples/ex12_resource/res.qrc)</b>

```xml
<RCC>
  <qresource prefix="icon">
    <file>images/setting.png</file>
    <file>images/pattern.png</file>
    <file>images/border.png</file>
  </qresource>
</RCC>
```

이제 터미널에서 위의 `pyrcc5` 명령을 실행하면 `res_rc.py`가 만들어집니다.

#### 예제 3 — 리소스 파일에서 그림 불러오기

"[예제3] 리소스 파일을 작성하여 label에 그림을 추가하여 보자." label의 이미지는 Designer의 속성 창에서(pixmap → 리소스 선택…), label_2는 QPixmap 객체를 생성하여 리소스 파일에서 이미지를 로드합니다. <b>resource file에서 로드할 때 경로는 `:/`로 표시합니다.</b>

🖼️ <b>화면 구성 — ex12_resource / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 240 × 120 · windowTitle: <b>Resource File 활용</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| label_2 | QLabel | geometry: (20, 20, 64, 64) |

📄 <b>[ex12_resource / Main.py](../examples/ex12_resource/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import *

import res_rc      # pyrcc5 로 만든 리소스 모듈. import 만 해도 등록된다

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

        # 리소스 파일 안의 그림은 경로가 ':/' 로 시작한다
        pixmap = QPixmap(':/icon/images/setting.png')

        self.label_2.setPixmap(pixmap)
        self.label_2.resize(pixmap.size())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 5 | `import res_rc` — pyrcc5로 만든 모듈을 import한다. 이 모듈의 함수를 직접 부르지는 않지만, import하는 순간 그 안의 그림들이 프로그램에 등록된다. <b>이 줄이 없으면 그림이 나오지 않는다.</b> |
| 23 | `':/icon/images/setting.png'` — `:/` + 접두사(`icon`) + `/` + qrc에 적힌 파일 경로(`images/setting.png`). |
| 25\~26 | 예제 2의 label_3과 같다. |

<p align="center">
<img src="../images/ex12_resource.png" width="240" alt="images 폴더를 다른 곳으로 옮겨도 그림이 나온다. 그림이 res_rc.py 안에 들어 있기 때문이다.">
<br><sub>images 폴더를 다른 곳으로 옮겨도 그림이 나온다. 그림이 res_rc.py 안에 들어 있기 때문이다.</sub>
</p>

> [!TIP]
> <b>더 알아보기</b>
>
> - 변환한 파일 이름을 `res_rc.py`로 하는 데는 이유가 있습니다. Designer에서 리소스를 사용한 .ui 파일을 pyuic로 변환하면, 변환된 코드 끝에 자동으로 `import res_rc`가 들어갑니다. 이름이 다르면 그 줄에서 오류가 납니다.
> - 그림 파일을 바꾸거나 추가했다면 `pyrcc5` 명령을 <b>다시 실행</b>해야 반영됩니다.
> - `pyrcc5`는 PyQt5의 도구입니다. PyQt6에는 이 도구가 들어 있지 않습니다.

## 6.8 Label의 background 이미지 — styleSheet로 그림 넣기

pixmap 속성을 사용하면 Label의 캡션과 이미지를 동시에 표시할 수 없습니다. 해결책은 무엇일까요? 실제로 Label에 `setPixmap()`을 하면 글자가 지워지고, `setText()`를 하면 그림이 지워집니다(실행해서 확인). 해결책은 다음 예제처럼 <b>styleSheet로 그림을 넣는 것</b>입니다.

"[예제 4] 다음 예제를 보고 styleSheet 속성의 리소스 추가 메뉴를 이해하라."

| styleSheet 속성 | 내용 |
|---|---|
| <b>`background-image`</b> | 배경에 타일 모양으로 이미지 배치<br>`background-repeat: false` : 타일 모양으로 배치하지 않음 |
| <b>`border-image`</b> | widget의 외곽 이미지 → widget 크기 변경 시 자동 적용 |
| <b>`image`</b> | widget 내부에 이미지 추가 → `image-position`으로 위치 변경 |

Qt 스타일시트 문서에 나오는 `background-repeat`의 값은 `repeat`, `repeat-x`, `repeat-y`, `no-repeat`입니다. 반복하지 않으려면 `background-repeat: no-repeat;`로 쓰는 것이 문서에 맞는 표기입니다. (`false`라고 써도 PyQt 5.15에서 반복되지 않는 것을 확인했습니다.)

세 Label에 쓸 styleSheet는 다음과 같습니다. Designer에서는 스타일시트 편집 창의 '리소스 추가' 메뉴에서 속성 이름을 고르고 그림을 선택하면 이 코드가 자동으로 삽입됩니다.

```text
image: url(:/icon/images/setting.png);  image-position: left;
border-image: url(:/icon/images/border.png);
background-image: url(:/icon/images/pattern.png);
```

🖼️ <b>화면 구성 — ex13_label_bg / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 400 × 230 · windowTitle: <b>Label의 배경 이미지</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| lblImage | QLabel | text: <b>image</b> · geometry: (20, 20, 150, 80) |
| lblBorder | QLabel | text: <b>border-image</b> · geometry: (20, 120, 150, 80) |
| lblBack | QLabel | geometry: (200, 20, 180, 180) |

📄 <b>[ex13_label_bg / Main.py](../examples/ex13_label_bg/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import *

import res_rc      # ':/icon/...' 경로를 쓰기 위해 필요하다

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

        # (1) image : 글자(캡션)와 그림을 함께 표시
        self.lblImage.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.lblImage.setStyleSheet(
            'image: url(:/icon/images/setting.png);'
            'image-position: left;')

        # (2) border-image : 크기가 바뀌어도 외곽에 맞춰지는 그림
        self.lblBorder.setAlignment(Qt.AlignCenter)
        self.lblBorder.setStyleSheet(
            'border-image: url(:/icon/images/border.png);')

        # (3) background-image : 타일처럼 반복해서 깔리는 배경
        self.lblBack.setText('background\nimage')
        self.lblBack.setAlignment(Qt.AlignCenter)
        self.lblBack.setStyleSheet(
            'background-image: url(:/icon/images/pattern.png);'
            'font: bold 14pt;')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 5 | styleSheet 안에서 `:/icon/…` 경로를 쓰므로 여기서도 `import res_rc`가 필요하다. |
| 23\~26 | `image`로 그림을 넣고 `image-position: left`로 왼쪽에 붙였다. 글자는 `setAlignment`로 오른쪽에 두어 그림과 겹치지 않게 했다. <b>캡션과 그림이 동시에 표시된다</b> — 앞에서 물은 문제의 해결책이다. |
| 29\~31 | `border-image`는 그림을 Label의 외곽에 맞춰 늘려서 그린다. Label 크기가 달라져도 자동으로 맞춰진다. |
| 35\~38 | `background-image`는 작은 그림(16×16)을 타일처럼 반복해서 배경에 깐다. 글꼴 설정도 같은 문자열 안에 함께 적었다. |

<p align="center">
<img src="../images/ex13_label_bg.png" width="400" alt="왼쪽 위: image + 글자 / 왼쪽 아래: border-image / 오른쪽: background-image (타일 반복)">
<br><sub>왼쪽 위: image + 글자 / 왼쪽 아래: border-image / 오른쪽: background-image (타일 반복)</sub>
</p>

## 6.9 ⑥ 자주 하는 실수

#### ❌ ① 그림이 나오지 않는다 (오류 메시지도 없다)

QPixmap은 파일을 못 찾아도 오류를 내지 않고 빈 그림을 만듭니다. 다음을 차례로 확인합니다.

- `print(pixmap.isNull())`이 True이면 경로가 틀린 것이다. 파일 이름의 철자, 확장자(.png / .jpg), 폴더 위치를 확인한다.
- 리소스 경로(`:/…`)를 쓴다면 `import res_rc`를 했는지, 접두사와 경로가 .qrc 내용과 같은지 확인한다.
- Windows 경로를 직접 쓸 때 `'C:\new\img.png'`처럼 쓰면 `\n`이 줄 바꿈으로 해석된다. `'C:/new/img.png'`처럼 `/`를 쓴다.

#### ❌ ② QPixmap을 QtWidgets에서 찾는다

<b>터미널 출력</b>

```text
ImportError: cannot import name 'QPixmap' from 'PyQt5.QtWidgets' (...)
```

`from PyQt5.QtGui import QPixmap`이 맞습니다.

#### ❌ ③ 글자나 그림이 잘려 보인다

Label의 크기가 내용보다 작기 때문입니다. `setGeometry`/`resize`로 크기를 키우거나, 그림이라면 `label.resize(pixmap.size())`, 글자라면 `label.adjustSize()`로 내용에 맞춥니다. 코드에서 `setText()`로 더 긴 글자로 바꿨을 때 특히 자주 생깁니다.

#### ❌ ④ HTML 태그가 글자 그대로 보인다 / 링크를 눌러도 반응이 없다

태그가 그대로 보이면 textFormat이 PlainText인지 확인합니다. 링크가 열리지 않으면 `setOpenExternalLinks(True)`가 빠진 것입니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - `ex10`의 30번째 줄(`setAlignment`)을 `Qt.AlignRight | Qt.AlignBottom`으로 바꿔 보세요.
> - `ex11`에서 그림 파일 이름을 일부러 틀리게 쓰고 터미널 출력을 확인해 보세요.
> - `ex13`의 26번째 줄을 `image-position: right;`로 바꾸고, 글자가 가려지지 않게 23번째 줄의 정렬도 바꿔 보세요.

> <b>📌 6장 핵심 정리</b>
>
> - QLabel은 사용자가 고칠 수 없는 글자나 그림을 보여 준다. 글자는 `setText()`, 그림은 `setPixmap()`.
> - QPixmap은 QtGui 모듈의 '그림 데이터'이다. `scaled` 계열 함수로 크기를 바꾸고 `size()`로 크기를 읽는다.
> - scaledContents가 True이면 그림이 Label 크기에 맞게 늘어난다.
> - Resource File(.qrc)은 `pyrcc5`로 .py로 바꿔 import하고, 경로는 `:/접두사/파일경로`로 쓴다.
> - 글자와 그림을 함께 보이려면 styleSheet의 `image`, `border-image`, `background-image`를 쓴다.

===================================================== CH 7

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 5장](ch05_qwidget-stylesheet.md) &nbsp;|&nbsp; [7장 →](ch07_qlcdnumber.md)
