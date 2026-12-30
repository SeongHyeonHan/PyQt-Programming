[📚 목차](../README.md) &nbsp;|&nbsp; [2장 →](ch02_hello-world.md)

# 1장 GUI와 PyQt 이해하기

> <b>🎯 이 장에서 배우는 것</b>
>
> - UI, CLI, GUI라는 말의 뜻
> - Python으로 GUI를 만드는 도구 세 가지와 PyQt의 특징
> - PyQt를 이루는 모듈과 이 교재에서 쓰는 모듈
> - PyQt5 설치와 설치 확인 방법

## 1.1 UI란 무엇인가

<b>UI(User Interface, 사용자 인터페이스)</b>는 "사람이 사물·시스템 사이에서 의사소통을 할 수 있도록 만들어진 매개체"입니다. 쉽게 말해 <b>사람과 컴퓨터가 서로 말을 주고받는 창구</b>입니다. 키보드·마우스·화면 같은 물리적인 하드웨어와, 화면에 보이는 버튼·메뉴 같은 논리적인 소프트웨어 요소를 모두 포함합니다.

UI는 다음과 같은 순서로 발전해 왔습니다.

| 종류 | 특징 | 예 |
|---|---|---|
| <b>Batch Interface<br>(일괄 처리)</b> | 시스템 운영자의 콘솔 말고는 실시간으로 주고받을 수 없음. 일을 한꺼번에 맡기고 결과를 나중에 받는 방식 | 입력: 천공카드, paper tape<br>출력: line printer |
| <b>CLI<br>(Command-line UI)</b> | 정해진 텍스트 명령을 키보드로 입력해서 상호작용. 거의 실시간으로 주고받을 수 있음 | 명령 프롬프트, 터미널 |
| <b>TUI<br>(Text-based UI)</b> | GUI라는 말이 생긴 뒤 CLI와 구분하려고 쓰는 말. 글자만으로 GUI처럼 화면 전체를 쓰고 마우스 같은 입력도 사용 | DOS의 Mdir, Vim |
| <b>GUI<br>(Graphic UI)</b> | 버튼이나 윈도우 같은 그래픽 요소를 사용. 보면 바로 알 수 있어 직관적임 | 윈도우, 리눅스, OS X 등 현대 운영체제 |

좋은 UI는 <b>직관적이고, 일관성 있고, 효율적으로</b> 쓸 수 있게 설계해야 합니다. 이 교재에서 만드는 프로그램은 모두 GUI 프로그램입니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>콘솔(console)</b> — 글자를 입력하고 글자로 결과를 보는 검은 화면. Windows의 '명령 프롬프트'나 'PowerShell', macOS의 '터미널'이 여기에 해당합니다. 이 교재에서는 '터미널'이라고 부릅니다.
> - <b>상호작용</b> — 사용자가 무언가를 하면 프로그램이 그에 맞게 반응하는 것.

## 1.2 Python으로 GUI를 만드는 도구

Python에서 GUI 프로그램을 만들 때 쓰는 대표적인 도구는 세 가지입니다.

| 도구 | 특징 |
|---|---|
| <b>TkInter</b> | Python의 공식 GUI 패키지라서 따로 설치할 필요가 없음. 다만 인터페이스가 구식이고 복잡한 프로그램 개발에는 맞지 않음 |
| <b>PySide</b> | Qt 제작사의 공식 Python 배포본. PyQt와 비슷하지만 LGPL License — 라이브러리로만 사용하는 경우에는 소스 코드를 공개하지 않아도 됨 |
| <b>PyQt ✔</b> | • Qt라는 C++의 cross platform GUI framework를 Python 모듈로 변환해 주는 도구<br> • Qt Designer: 쉽고 빠르게 직관적인 인터페이스를 설계하게 해 주는 GUI 편집 도구<br> • 운영체제에 상관없이 같은 코드로 각 운영체제에서 동작하는 프로그램을 개발할 수 있음<br> • `pip install PyQt5` 명령으로 설치하며, Anaconda를 설치하면 함께 설치됨<br> • GPL License — 외부에 배포할 때 해당 소프트웨어의 소스를 공개해야 함 |

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>Qt('큐트'라고 읽음)</b> — C++ 언어로 만든 GUI 개발 도구 모음. 창, 버튼, 글자 표시 같은 부품이 미리 만들어져 있습니다. PyQt는 이 Qt를 Python에서 쓸 수 있게 연결해 주는 다리입니다.
> - <b>framework(프레임워크)</b> — 프로그램의 뼈대와 부품을 미리 만들어 둔 것. 우리는 필요한 부품을 골라 조립만 하면 됩니다.
> - <b>cross platform(크로스 플랫폼)</b> — Windows, macOS, Linux처럼 서로 다른 운영체제에서 똑같이 동작한다는 뜻.
> - <b>License(라이선스)</b> — 소프트웨어를 어떤 조건으로 써도 되는지 정해 둔 약속. 공부할 때는 신경 쓰지 않아도 되지만, 만든 프로그램을 다른 사람에게 배포할 때는 조건을 확인해야 합니다.

## 1.3 PyQt의 주요 모듈

PyQt API는 "클래스와 메서드의 큰 집합체"이고, 기능별로 30개 이상의 <b>모듈</b>로 나뉘어 있습니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>API</b> — 다른 사람이 만든 기능을 가져다 쓸 수 있게 열어 둔 사용법의 모음.
> - <b>클래스(class)</b> — 물건의 <i>설계도</i>. 예를 들어 `QLabel`은 '글자를 보여 주는 부품'의 설계도입니다.
> - <b>객체(object)</b> — 설계도로 실제로 만들어 낸 <i>물건</i>. `label = QLabel()`이라고 쓰면 Label 하나가 만들어집니다.
> - <b>메서드(method)</b> — 객체가 할 수 있는 <i>동작</i>. `label.setText("안녕")`처럼 객체 이름 뒤에 점(.)을 찍고 부릅니다. 이 교재에서는 '함수'와 같은 뜻으로 씁니다.
> - <b>모듈(module)</b> — 관련 있는 클래스를 한 파일(묶음)에 모아 둔 것. `import`로 불러와야 쓸 수 있습니다.

| 모듈 | 내용 | 이 교재에서 쓰는 곳 |
|---|---|---|
| <b>QtCore</b> | event loop, signal/slot 등의 핵심 클래스 포함. GUI가 아닌 기능(시간, 파일, 디렉토리, threads 구현 등)에 사용 | `Qt.AlignCenter` 같은 상수 |
| <b>QtGui</b> | windowing system 통합, 이벤트 핸들링, 2D 그래픽, 이미징, font. 보통 QtWidgets와 같은 더 높은 레벨의 API와 함께 사용 | `QPixmap` (6장) |
| <b>★ QtWidgets</b> | desktop style UI를 만들기 위한 UI 요소들의 클래스 포함 | 모든 Widget (전 장) |
| <b>QtMultimedia</b> | 멀티미디어를 위한 클래스들과 camera access를 위한 API 제공 | — |
| <b>QtNetwork</b> | 네트워크 프로그래밍을 위한 클래스들 포함 | — |
| <b>QtSql</b> | 데이터베이스와 연동하기 위한 클래스들 포함 | — |
| <b>QtXml</b> | xml 파일을 다루기 위한 클래스들 포함 | — |
| <b>QtWebKit</b> | 웹 브라우저를 위한 클래스들 포함 | — (아래 설명 참고) |
| <b>QtSerialPort</b> | 시스템의 시리얼 포트 제어를 위한 클래스들 포함 | — |
| <b>QtOpenGL</b> | QtWidgets 기반 app에서 OpenGL 사용을 위한 클래스 포함 | — |

자세한 내용은 https://doc.bccnsoft.com/docs/PyQt5/index.html 참조

> [!TIP]
> <b>더 알아보기</b>
>
> - 입문 단계에서는 표에서 ★로 표시한 <b>QtWidgets</b> 하나만 기억해도 충분합니다. 창, Label, 버튼이 모두 이 모듈에 들어 있습니다.
> - QtWebKit은 Qt 5.6부터 Qt에서 빠졌고, 웹 화면 기능은 QtWebEngine 모듈이 이어받았습니다. `pip install PyQt5`로 설치한 PyQt5에는 QtWebKit이 들어 있지 않습니다.

## 1.4 PyQt5 설치와 확인

설치 명령은 한 줄입니다. 터미널(명령 프롬프트)을 열고 입력합니다.

<b>터미널에 입력</b>

```bash
pip install PyQt5
```

설치가 잘 되었는지는 다음 명령으로 확인합니다. 버전 번호(예: `5.15.x`)가 나오면 성공입니다.

<b>터미널에 입력</b>

```bash
python -c "from PyQt5.QtCore import PYQT_VERSION_STR; print(PYQT_VERSION_STR)"
```

> [!WARNING]
> <b>주의 — 설치할 때 자주 겪는 문제</b>
>
> - `ModuleNotFoundError: No module named 'PyQt5'` — PyQt5가 설치되지 않았거나, 설치한 Python과 실행하는 Python이 서로 다른 경우입니다. `python -m pip install PyQt5`처럼 <i>실행에 쓰는 그 python</i>으로 설치하면 대부분 해결됩니다.
> - Windows에서 `python` 명령이 없다고 나오면 `py`로 바꿔서 입력해 봅니다. (예: `py -m pip install PyQt5`)
> - 대소문자에 주의합니다. import할 때는 반드시 `PyQt5`(P, Q 대문자)라고 써야 합니다.

> <b>📌 1장 핵심 정리</b>
>
> - UI는 사람과 컴퓨터가 의사소통하는 창구이고, GUI는 버튼·윈도우 같은 그래픽 요소를 쓰는 UI이다.
> - PyQt는 C++로 만든 Qt를 Python에서 쓸 수 있게 해 주는 도구이며, 같은 코드가 여러 운영체제에서 동작한다.
> - 화면 부품(Widget)은 QtWidgets 모듈에 들어 있다.
> - 설치는 `pip install PyQt5`.

===================================================== CH 2

---

[📚 목차](../README.md) &nbsp;|&nbsp; [2장 →](ch02_hello-world.md)
