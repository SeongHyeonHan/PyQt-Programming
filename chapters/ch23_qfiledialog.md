[📚 목차](../README.md) &nbsp;|&nbsp; [← 22장](ch22_qtoolbar.md) &nbsp;|&nbsp; [24장 →](ch24_qmessagebox.md)

# 23장 Dialog와 QFileDialog — 파일을 고르는 창

> <b>🎯 이 장에서 배우는 것</b>
>
> - Dialog가 무엇이고 modal과 modeless가 어떻게 다른지
> - Qt가 미리 만들어 둔 표준 Dialog의 종류
> - QFileDialog로 파일과 폴더를 고르는 방법
> - 고른 경로에서 파일 이름만 꺼내는 두 가지 방법

## 23.1 Dialog란?

<b>Dialog(대화 상자)</b>는 메인 윈도우 위에 popup되어 표시되는 작은 창입니다. 모든 Dialog 클래스의 부모 클래스는 <b>QDialog</b>입니다.

- 간단한 작업이나 사용자와의 간단한 통신을 위해 사용한다. ('저장할까요?', '파일을 고르세요' 등)
- 사용하는 방식에 따라 모달(modal)과 모델리스(modeless)로 구분한다.
  - <b>Modal</b>: Dialog가 활성화된 후 닫을 때까지 다른 작업을 수행할 수 없음
  - <b>Modeless</b>: 활성화된 채로 다른 작업을 수행할 수 있음
- 일반적으로 Ok, Cancel 버튼으로 윈도우를 닫는다.
- 사용자가 필요에 의해 만들 수 있으며(25장), 표준으로 제공되는 dialog도 존재한다.

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>modal</b>: 그 창을 닫기 전에는 뒤의 창을 누를 수 없는 방식. '다른 이름으로 저장' 창이 대표적이다.
> - <b>modeless</b>: 창을 띄워 둔 채로 뒤의 창도 쓸 수 있는 방식. 문서 편집기의 '찾기' 창이 대표적이다.

### 표준 Dialog

| 클래스 | 용도 |
|---|---|
| <b>QColorDialog</b> | 색을 선택하기 위한 dialog |
| <b>QFileDialog</b> | 파일이나 디렉터리를 선택하기 위한 dialog → <b>이 장</b> |
| <b>QFontDialog</b> | 폰트 선택을 위한 dialog |
| <b>QInputDialog</b> | 사용자로부터 입력을 받기 위한 간단한 dialog |
| <b>QMessageBox</b> | 사용자에게 알리거나, 응답을 받을 수 있는 modal dialog → <b>24장</b> |
| <b>QProgressDialog</b> | 진행 상태를 보여 주고, 진행 취소가 가능한 dialog |

표준 Dialog는 Designer에서 만들지 않습니다. <b>코드 한 줄로 띄우고, 사용자가 고른 결과를 돌려받습니다.</b>

## 23.2 ① QFileDialog의 역할과 사용 목적

<b>파일이나 디렉터리를 선택할 수 있는 dialog window</b>입니다. '열기', '다른 이름으로 저장' 창이 이것입니다. QFileDialog는 파일을 실제로 열거나 저장하지는 않고, 사용자가 고른 <b>경로(문자열)</b>만 알려 줍니다. 그 경로로 무엇을 할지는 우리가 코드로 씁니다.

Static 메서드를 사용하여 file 관련 dialog를 표시합니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>static 메서드</b>: 객체를 만들지 않고 `클래스이름.함수()`로 바로 부르는 함수. `QFileDialog.getOpenFileName(…)`처럼 쓴다. 객체에 속한 함수가 아니므로 첫 인자로 self를 넘길 필요가 없다.
> - <b>디렉터리(directory)</b>: 폴더.
> - <b>tuple</b>: 여러 값을 하나로 묶은 것. `('a.txt', '텍스트 파일(*.txt)')`처럼 괄호로 표시하며, `값[0]`, `값[1]`로 꺼낸다.

## 23.3 ② 주요 함수

| 메서드 | 내용 |
|---|---|
| <b>getOpenFileName(…)</b> | 하나의 파일을 열기 위한 dialog 표시. <b>(파일 경로, filter) 형태의 tuple 리턴</b> |
| <b>getOpenFileNames(…)</b> | 여러 개의 파일을 열기 위한 dialog 표시. ([파일 경로1, 파일 경로2, …], filter) 형태의 tuple 리턴 |
| <b>getSaveFileName(…)</b> | 하나의 파일을 저장하기 위한 dialog 표시. 선택된 파일은 존재하지 않는 파일일 수 있음. (파일 경로, filter) 형태의 tuple 리턴 |
| <b>getExistingDirectory(…)</b> | 사용자로부터 선택된 directory를 반환 (문자열) |
| <b>getExistingDirectoryUrl(…)</b> | 원격 directory에 접근할 수 있도록 QUrl class 리턴 |
| <b>getOpenFileUrl(…)<br>getOpenFileUrls(…)<br>getSaveFileUrl(…)</b> | 각각 getOpenFileName, getOpenFileNames, getSaveFileName과 동일하나 remote file을 선택할 수 있고 QUrl로 리턴 |

### 파라미터

```python
QFileDialog.getOpenFileName(parent, caption, directory, filter, initialFilter, options)
QFileDialog.getSaveFileName(parent, caption, directory, filter, initialFilter, options)
QFileDialog.getExistingDirectory(parent, caption, directory)
```

- 특정 파일을 열기/저장하기 위한 QFileDialog window를 화면에 표시한다.
- 리턴: `('선택한 파일의 경로', '선택한 파일의 필터')` 형태의 tuple
- Cancel 시 `('', initialFilter)` 리턴 — <b>경로가 빈 문자열</b>이다.

| 파라미터 | 내용 |
|---|---|
| <b>parent</b> | dialog의 부모 창. 보통 `self`를 넘긴다. dialog가 그 창의 가운데에 뜨고, 닫을 때까지 그 창을 쓸 수 없다 |
| <b>caption</b> | dialog title에 표시될 문자열 |
| <b>directory</b> | file dialog가 작업할 폴더. 파일명이 있다면 그 파일이 선택됨. 빈 문자열이면 현재 작업 폴더 |
| <b>filter</b> | 표시할 파일의 확장자 → `"이미지 파일(*.jpg *.png);;텍스트 파일(*.txt)"` 형식 |
| <b>initialFilter</b> | 필터가 여러 개일 경우 최초 표시할 filter → `'텍스트 파일(*.txt)'` |
| <b>options</b> | 세부 동작 설정. 예) getSaveFileName에 `QFileDialog.DontConfirmOverwrite`를 주면 기존 파일이 선택될 경우 덮어쓸지 확인 요청을 하지 않는다 |

> [!TIP]
> <b>더 알아보기 — filter 쓰는 법</b>
>
> - 필터 하나는 `설명(패턴)` 모양이다. 설명은 아무 글자나 쓸 수 있고, 괄호 안의 패턴이 실제로 걸러 내는 조건이다. `*`는 '아무 글자나'라는 뜻이므로 `*.txt`는 txt로 끝나는 모든 파일이다.
> - 한 필터에 확장자가 여러 개면 괄호 안에서 <b>빈칸</b>으로 나눈다: `JPEG(*.jpg *.jpeg)`
> - 필터가 여러 개면 <b>세미콜론 두 개(`;;`)</b>로 나눈다.
> - `initialFilter`에는 filter에 쓴 것과 <b>글자 하나 다르지 않게</b> 같은 문자열을 적어야 한다.

## 23.4 ③ 코드 예제

"[예제1] 다음 예제의 코드를 분석하고 QFileDialog의 메서드를 이해하라." 버튼 네 개가 각각 다른 dialog를 띄우고, 고른 결과를 옆에 표시합니다.

- getOpenFile, getSaveFile: 선택된 파일의 <b>파일명.확장자</b>만 표시
- getExistingDirectory: 선택된 폴더의 경로 표시
- getExistingDirectoryUrl: QUrl을 `.toString()` 메서드를 사용하여 문자열로 표시하고, 아래 Label에 선택된 Url 경로를 링크로 표시 → click 시 이동 (`openExternalLinks = True`이어야 함, 6장)

> [!TIP]
> <b>파일명.확장자 획득 방법</b>
>
> dialog가 돌려주는 것은 `C:/work/memo/todo.txt` 같은 전체 경로입니다. 여기서 `todo.txt`만 꺼내는 방법은 두 가지입니다.
>
> 1. Qt의 클래스 활용: <b>QFileInfo</b> class<br>`finfo = QFileInfo('경로명')` → `finfo.filePath()`는 경로 추출, `finfo.fileName()`은 파일명 추출
> 2. Python의 split 메서드 활용 → `'경로명'.split('/')[-1]`<br>경로를 `/`로 잘라 만든 리스트의 마지막 조각이 파일 이름이다.

🖼️ <b>화면 구성 — ex41_filedialog / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 460 × 230 · windowTitle: <b>QFileDialog의 이해</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| gridLayout | 격자 Layout |   |
| └&nbsp;btnOpenFile | QPushButton | 0행 0열 · text: <b>getOpenFile</b> |
| └&nbsp;lblOpen | QLabel | 0행 1열 · text: <b>선택파일 없음</b> |
| └&nbsp;btnSaveFile | QPushButton | 1행 0열 · text: <b>getSaveFile</b> |
| └&nbsp;lblSave | QLabel | 1행 1열 · text: <b>선택파일 없음</b> |
| └&nbsp;btnDir | QPushButton | 2행 0열 · text: <b>getExistingDirectory</b> |
| └&nbsp;linDir | QLineEdit | 2행 1열 · readOnly: true |
| └&nbsp;btnDirUrl | QPushButton | 3행 0열 · text: <b>getExistingDirectoryUrl</b> |
| └&nbsp;linUrl | QLineEdit | 3행 1열 · readOnly: true |
| └&nbsp;lblUrl | QLabel | 4행 1열 · text: <b>선택된 경로 없음</b> · openExternalLinks: true |

📄 <b>[ex41_filedialog / Main.py](../examples/ex41_filedialog/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtCore import QFileInfo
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

        self.btnOpenFile.clicked.connect(self.open_file)
        self.btnSaveFile.clicked.connect(self.save_file)
        self.btnDir.clicked.connect(self.select_dir)
        self.btnDirUrl.clicked.connect(self.select_dir_url)

    def open_file(self):
        # (parent, caption, directory, filter, initialFilter)
        file_info = QFileDialog.getOpenFileName(
            self, '파일 열기', '',
            '모든 파일(*.*);;이미지 파일(*.jpg *.png);;텍스트 파일(*.txt)',
            '텍스트 파일(*.txt)')
        print('getOpenFileName :', file_info)      # (파일 경로, 선택한 필터)
        path = file_info[0]
        if path:                                   # 취소하면 빈 문자열이다
            finfo = QFileInfo(path)                # 방법 1 : QFileInfo 클래스
            self.lblOpen.setText(finfo.fileName())

    def save_file(self):
        path, selected = QFileDialog.getSaveFileName(
            self, '파일 저장', '', '텍스트 파일(*.txt);;모든 파일(*.*)')
        print('getSaveFileName :', (path, selected))
        if path:
            self.lblSave.setText(path.split('/')[-1])   # 방법 2 : split

    def select_dir(self):
        path = QFileDialog.getExistingDirectory(self, '폴더 선택', '')
        print('getExistingDirectory :', path)
        if path:
            self.linDir.setText(path)

    def select_dir_url(self):
        url = QFileDialog.getExistingDirectoryUrl(self, '폴더 선택')
        print('getExistingDirectoryUrl :', url)
        if not url.isEmpty():
            text = url.toString()                  # QUrl -> 문자열
            self.linUrl.setText(text)
            self.lblUrl.setText('<a href="{0}">{0}</a>'.format(text))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 23.5 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 2 | 파일 정보를 다루는 `QFileInfo`를 import한다. `QFileDialog`는 3번째 줄의 `PyQt5.QtWidgets`에 들어 있다. |
| 27\~30 | `getOpenFileName()`을 부르면 '열기' 창이 뜨고, <b>사용자가 창을 닫을 때까지 이 줄에서 기다린다.</b> 인자는 차례로 부모 창, 제목, 처음 폴더(빈 문자열), 필터 세 개, 처음 선택될 필터이다. 긴 문자열이라 괄호 안에서 여러 줄로 나누었다. |
| 31\~32 | 돌려받은 값은 (경로, 필터) tuple이다. `file_info[0]`이 경로이다. |
| 33 | <b>취소했는지 확인한다.</b> 취소하면 경로가 빈 문자열이고, 빈 문자열은 `if`에서 거짓으로 취급되므로 아래 줄을 건너뛴다. |
| 34\~35 | 방법 1: `QFileInfo` 객체를 만들고 `fileName()`으로 파일 이름만 꺼내 Label에 쓴다. |
| 38\~39 | `getSaveFileName()`. tuple을 `path, selected = …`처럼 변수 두 개로 바로 나누어 받을 수도 있다. |
| 42 | 방법 2: `split('/')[-1]`로 파일 이름만 꺼낸다. |
| 45\~48 | `getExistingDirectory()`는 tuple이 아니라 <b>폴더 경로 문자열 하나</b>를 돌려준다. |
| 51\~53 | `getExistingDirectoryUrl()`은 `QUrl` 객체를 돌려준다. 문자열이 아니므로 취소했는지는 `url.isEmpty()`로 확인한다. |
| 54\~56 | `toString()`으로 문자열로 바꾼다. Label에는 `<a href="주소">글자</a>` 모양의 링크로 넣었다. `'{0}'.format(text)`는 `{0}` 자리에 text를 끼워 넣는다. |

## 23.6 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex41_filedialog.png" width="399" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex41_filedialog_b.png" width="399" alt="네 버튼으로 차례로 선택한 뒤"><br><sub>네 버튼으로 차례로 선택한 뒤</sub></td>
</tr>
</table>

아래는 `C:/work/memo/todo.txt`, `C:/work/memo/result.txt`, `C:/Windows` 폴더를 차례로 골랐을 때의 출력입니다. (파일 선택 창 자체는 운영체제가 그려 주는 창이라 그림으로 싣지 않았습니다.)

<b>실행 결과 (터미널 출력)</b>

```text
getOpenFileName : ('C:/work/memo/todo.txt', '텍스트 파일(*.txt)')
getSaveFileName : ('C:/work/memo/result.txt', '텍스트 파일(*.txt)')
getExistingDirectory : C:/Windows
getExistingDirectoryUrl : PyQt5.QtCore.QUrl('file:///C:/Windows')
# getOpenFile 을 누르고 취소한 경우
getOpenFileName : ('', '텍스트 파일(*.txt)')
```

- 경로의 구분 글자는 Windows에서도 `\`가 아니라 `/`로 돌아온다. 그래서 `split('/')`가 동작한다.
- 마지막 줄: 취소하면 경로가 빈 문자열이고, 필터 자리에는 처음 필터(initialFilter)가 그대로 온다(실행해서 확인).
- getSaveFile은 아직 없는 파일 이름을 입력해도 된다. 파일이 만들어지지는 않는다.

## 23.7 실습 — 이미지 뷰어

다음 프로그램을 작성합니다.

- 열기 버튼으로 QFileDialog를 이용하여 파일 선택
- 파일이 선택되면 선택된 그림을 화면에 표시하고 파일명을 윈도우 타이틀에 표시
  - ScrollArea widget, Label widget, QPixmap class 이용 (6장, 13장)
  - ScrollArea는 내부 widget에 대해 layout을 지정해야 함
  - 파일명을 윈도우 타이틀에 "이미지뷰어 : 파일이름.확장자" 형태로 표시
  - 필터는 bmp, jpg, jpeg, png, gif, ico로 설정

아래는 이 조건에 맞춰 작성한 예시 답안입니다. 먼저 스스로 만들어 본 뒤 비교해 보세요.

🖼️ <b>화면 구성 — ex42_imageviewer / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 420 × 340 · windowTitle: <b>이미지뷰어</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;scrollArea | QScrollArea |   |
| │&nbsp;└&nbsp;scrollAreaWidgetContents | QWidget |   |
| │&nbsp;│&nbsp;└&nbsp;verticalLayout_2 | 수직 Layout |   |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;lblImage | QLabel | alignment: AlignLeading\|AlignLeft\|AlignTop |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;horizontalSpacer | Spacer | Horizontal |
| │&nbsp;└&nbsp;btnOpen | QPushButton | text: <b>열기</b> |

📄 <b>[ex42_imageviewer / Main.py](../examples/ex42_imageviewer/Main.py)</b>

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

        self.btnOpen.clicked.connect(self.openImage)

    def openImage(self):
        show_filter = ("모든 파일(*.*);;비트맵 파일(*.bmp);;JPEG(*.jpg *.jpeg);;"
                       "GIF(*.gif);;PNG(*.png);;ICO(*.ico)")
        init_filter = "JPEG(*.jpg *.jpeg)"
        file_info = QFileDialog.getOpenFileName(
            self, '그림 열기', '', show_filter, init_filter)
        if not file_info[0]:                 # 취소를 누른 경우
            return

        pixmap = QPixmap(file_info[0])
        if pixmap.isNull():                  # 그림 파일이 아닌 경우
            QMessageBox.warning(self, '이미지뷰어', '그림 파일이 아닙니다.')
            return

        self.lblImage.setPixmap(pixmap)
        self.lblImage.resize(pixmap.size())
        file_name = file_info[0].split('/')[-1]
        self.setWindowTitle('이미지뷰어 : ' + file_name)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 화면 | Scroll Area를 놓고, 그 안쪽(`scrollAreaWidgetContents`)에 Label(`lblImage`)을 올린 뒤 <b>Scroll Area를 선택하고 수직으로 배치</b>를 눌러 안쪽에 Layout을 지정한다. Label의 text는 비우고 alignment를 왼쪽·위로 한다. 그 다음 Main Window에 수직 Layout을 지정한다. |
| 23\~25 | 보여 줄 필터 여섯 개와 처음 선택될 필터. 문자열 두 개를 괄호 안에 나란히 쓰면 하나로 이어진다. |
| 26\~29 | 파일을 고르게 하고, 취소했으면 `return`으로 함수를 끝낸다. |
| 31\~34 | 고른 파일로 QPixmap을 만든다. 그림 파일이 아니면 `isNull()`이 True가 되므로 경고 창(24장)을 띄우고 끝낸다. |
| 36\~37 | Label에 그림을 넣고 Label의 크기를 그림 크기에 맞춘다(6장). 그림이 Scroll Area보다 크면 스크롤 바가 생긴다. |
| 38\~39 | 경로에서 파일 이름만 꺼내 창 제목을 바꾼다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex42_imageviewer.png" width="397" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex42_imageviewer_b.png" width="397" alt="640×420 크기의 sample.png를 연 화면"><br><sub>640×420 크기의 sample.png를 연 화면</sub></td>
</tr>
</table>

예제 폴더의 `images/sample.png`로 시험해 볼 수 있습니다.

## 23.8 ⑥ 자주 하는 실수

#### ❌ ① 취소했을 때를 확인하지 않는다

취소하면 경로가 빈 문자열입니다. 확인하지 않고 그대로 쓰면 Label이 빈칸이 되거나, 파일을 열 때 오류가 납니다. dialog를 부른 다음에는 항상 `if path:`로 확인합니다.

#### ❌ ② 돌려받은 값을 그대로 경로로 쓴다

`getOpenFileName()`과 `getSaveFileName()`은 문자열이 아니라 <b>tuple</b>을 돌려줍니다. `QPixmap(file_info)`처럼 통째로 넘기면 오류가 납니다. `file_info[0]`을 씁니다. 반대로 `getExistingDirectory()`는 문자열 하나이므로 `[0]`을 붙이면 첫 글자만 나옵니다.

#### ❌ ③ 필터를 세미콜론 하나로 나눈다

필터와 필터 사이는 `;;`(두 개)입니다. 하나만 쓰면 전체가 필터 하나로 취급됩니다.

#### ❌ ④ initialFilter가 적용되지 않는다

filter 안에 적은 문자열과 빈칸 하나까지 똑같아야 합니다. 변수에 담아 두고 두 곳에서 같이 쓰면 틀릴 일이 없습니다.

#### ❌ ⑤ 파일을 골랐는데 저장되거나 열리지 않는다

QFileDialog는 경로만 알려 줍니다. 실제로 읽고 쓰는 일은 `QPixmap(경로)`, `open(경로)`처럼 우리가 해야 합니다.

> <b>📌 23장 핵심 정리</b>
>
> - Dialog는 메인 윈도우 위에 뜨는 작은 창이고, modal은 닫을 때까지 다른 작업을 막는다.
> - `QFileDialog.getOpenFileName(self, 제목, 폴더, 필터)`는 (경로, 필터) tuple을 돌려준다.
> - 취소하면 경로가 빈 문자열이다. `if path:`로 확인한다.
> - 필터는 `"설명(*.확장자 *.확장자);;설명(*.확장자)"` 모양이다.
> - 파일 이름만 꺼내려면 `QFileInfo(경로).fileName()` 또는 `경로.split('/')[-1]`.

===================================================== CH 24

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 22장](ch22_qtoolbar.md) &nbsp;|&nbsp; [24장 →](ch24_qmessagebox.md)
