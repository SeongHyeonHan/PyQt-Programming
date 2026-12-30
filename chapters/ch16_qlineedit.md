[📚 목차](../README.md) &nbsp;|&nbsp; [← 15장](ch15_calculator.md) &nbsp;|&nbsp; [17장 →](ch17_qcombobox.md)

# 16장 QLineEdit — 한 줄 입력 칸

> <b>🎯 이 장에서 배우는 것</b>
>
> - 사용자가 입력한 글자를 읽고 쓰는 방법
> - QLineEdit의 시그널 다섯 가지와 발생 시점
> - echoMode로 비밀번호 입력 칸 만들기
> - InputMask와 Validator로 잘못된 입력 막기

## 16.1 ① 역할과 사용 목적

QLineEdit는 <b>글자를 입력받을 수 있는 한 줄짜리 에디터 widget</b>입니다. 이름, 아이디, 비밀번호, 검색어처럼 짧은 글자를 사용자에게서 받을 때 씁니다. 지금까지의 Widget은 프로그램이 사용자에게 <i>보여 주거나</i> 사용자가 <i>누르는</i> 것이었는데, 이 장부터는 사용자가 <i>값을 넣는</i> Widget을 배웁니다.

undo, redo, cut, copy, paste, drag and drop을 지원합니다. 즉 <kbd>Ctrl</kbd>+<kbd>Z</kbd>(되돌리기), <kbd>Ctrl</kbd>+<kbd>C</kbd>/<kbd>V</kbd>(복사/붙여넣기) 같은 기능이 코드 없이 동작합니다.

## 16.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>clearButtonEnabled</b> | 오른쪽에 내용을 clear할 수 있는 버튼 표시 | `setClearButtonEnabled(True)` |
| <b>dragEnabled</b> | LineEdit에 선택된 글자들의 드래그 여부 (default: False) | `setDragEnabled(True)` |
| <b>echoMode</b> | • Normal: 입력된 글자 그대로 표시<br>• NoEcho: 아무 글자도 표시 안 함 → 패스워드 길이도 숨길 경우<br>• Password: platform에 정의된 패스워드 mask 글자로 표시<br>• PasswordEchoOnEdit: 편집하는 동안만 글자 표시 | `setEchoMode(QLineEdit.Password)`<br>값: `QLineEdit.Normal`, `NoEcho`, `Password`, `PasswordEchoOnEdit` |
| <b>maxLength</b> | 최대 입력받을 길이 지정 | `setMaxLength(10)` |
| <b>placeholderText</b> | LineEdit에 미리 보여질 글자 (회색으로 표시됨) | `setPlaceholderText('안내 글자')` |
| <b>readOnly</b> | 읽기 전용 속성으로 변경 | `setReadOnly(True)` |

| 시그널 | 내용 |
|---|---|
| <b>editingFinished()</b> | enter 키 눌림 / 포커스 이동 시 발생 |
| <b>inputRejected()</b> | 가능한 입력으로 허용하지 않은 입력 발생 시 발생 |
| <b>returnPressed()</b> | enter 키가 눌리면 발생 |
| <b>textChanged(text)</b> | LineEdit 내용 변경 시 발생 → `.setText()` 메서드에 의해서도 발생 |
| <b>textEdited(text)</b> | LineEdit 내용 변경 시 발생 사용자가 직접 고쳤을 때만 발생하고 `setText()`로는 발생하지 않는다 |

| 메서드 | 내용 |
|---|---|
| <b>setText()</b> | LineEdit widget에 문자열 기입 |
| <b>displayText()</b> | LineEdit widget의 문자열을 보이는 그대로 획득 |
| <b>text()</b> | LineEdit widget에 입력된 문자열을 표시(획득) → echo 모드 무관 |
| <b>hasAcceptableInput()</b> | 입력이 input mask와 validator에 만족하는지 판단 |
| <b>`clear()`</b> | 내용을 모두 지운다 |

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>echo(에코)</b> — 입력한 글자를 화면에 되비춰 보여 주는 것. echoMode는 '어떻게 보여 줄 것인가'입니다.
> - <b>mask 글자</b> — 비밀번호를 가릴 때 대신 보여 주는 글자(●, \* 등). 운영체제(platform)에 따라 모양이 다릅니다.
> - <b>placeholder</b> — 아직 아무것도 입력하지 않았을 때 "여기에 무엇을 쓰세요" 하고 흐리게 보여 주는 안내 글자. 입력을 시작하면 사라지며, `text()`로 읽히지 않습니다.

## 16.3 ③ 코드 예제 — QLineEdit의 특성

"[예제1] 다음 코드를 분석하고 QLineEdit의 특징에 대해 파악하라."

| objectName | 역할 |
|---|---|
| <b>linIn</b> | 텍스트를 입력해 보고 signal에 대해 이해하라 (placeholder: Input Text...) |
| <b>linSet, setText 버튼</b> | linSet의 내용을 linIn에 표시 |
| <b>Password / NoEcho</b> | lineEdit의 echo mode 변경 (라디오 버튼) |
| <b>lineEdit</b> | echo mode가 적용되는 입력 칸 (placeholder: 표시할 line edit) |
| <b>lblMsg1, lblMsg2</b> | lineEdit의 내용을 두 가지 메서드(`displayText()`, `text()`)로 표시 |

아래는 수업에서 쓰는 `gui.ui`의 구성과 `Main.py`입니다. 이 장부터의 예제는 14장에서 배운 Layout으로 화면을 구성합니다. placeholderText, echoMode, 라디오 버튼의 처음 선택(checked), 버튼 그룹(`radioEcho`)은 Designer에서 정해 두었습니다.

🖼️ <b>화면 구성 — ex32_lineedit / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 250 × 250 · windowTitle: <b>MainWindow</b> · 버튼 그룹: <b>radioEcho</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout_5 | 수직 Layout |   |
| └&nbsp;groupBox | QGroupBox | title: <b>signal</b> |
| │&nbsp;└&nbsp;verticalLayout_3 | 수직 Layout |   |
| │&nbsp;│&nbsp;└&nbsp;linIn | QLineEdit | placeholderText: Input Text... |
| │&nbsp;│&nbsp;└&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;linSet | QLineEdit |   |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;btnSet | QPushButton | text: <b>setText</b> |
| └&nbsp;groupBox_2 | QGroupBox | title: <b>echo mode</b> |
| │&nbsp;└&nbsp;verticalLayout_4 | 수직 Layout |   |
| │&nbsp;│&nbsp;└&nbsp;horizontalLayout_4 | 수평 Layout |   |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;radioPass | QRadioButton | text: <b>Password</b> · 버튼 그룹: <b>radioEcho</b> · checked: true |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;radioNoecho | QRadioButton | text: <b>NoEcho</b> · 버튼 그룹: <b>radioEcho</b> |
| │&nbsp;│&nbsp;└&nbsp;lineEdit | QLineEdit | placeholderText: 표시할 line edit · echoMode: Password |
| │&nbsp;│&nbsp;└&nbsp;horizontalLayout_2 | 수평 Layout |   |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;lblMsg1 | QLabel | text: <b>.displayText() 사용</b> |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;btnDisp | QPushButton | text: <b>displayText</b> · sizePolicy: 수평 Maximum, 수직 Fixed |
| │&nbsp;│&nbsp;└&nbsp;horizontalLayout_3 | 수평 Layout |   |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;lblMsg2 | QLabel | text: <b>.text() 사용</b> |
| │&nbsp;│&nbsp;│&nbsp;└&nbsp;btnText | QPushButton | text: <b>text()</b> · sizePolicy: 수평 Maximum, 수직 Fixed |

📄 <b>[ex32_lineedit / Main.py](../examples/ex32_lineedit/Main.py)</b>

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

        self.linIn.editingFinished.connect(self.linIn_editingFinished)
        self.linIn.returnPressed.connect(self.linIn_returnPressed)
        self.linIn.textChanged.connect(self.linIn_textChanged)
        self.linIn.textEdited.connect(self.linIn_textEdited)
        self.btnSet.clicked.connect(self.btnSet_clicked)
        self.btnDisp.clicked.connect(self.btnDisp_clicked)
        self.btnText.clicked.connect(self.btnText_clicked)
        self.radioEcho.buttonClicked.connect(self.change_Echo)

    def linIn_editingFinished(self):
        print('editingFinished', self.linIn.text())

    def linIn_returnPressed(self):
        print('returnPressed', self.linIn.text())

    def linIn_textChanged(self, arg):
        print('textChanged', arg)

    def linIn_textEdited(self, arg):
        print('textEdited', arg)

    def btnSet_clicked(self):
        self.linIn.setText(self.linSet.text())

    def btnDisp_clicked(self):
        self.lblMsg1.setText(self.lineEdit.displayText())

    def btnText_clicked(self):
        self.lblMsg2.setText(self.lineEdit.text())

    def change_Echo(self, radiobtn):
        if radiobtn == self.radioPass:
            self.lineEdit.setEchoMode(QLineEdit.Password)
        else:
            self.lineEdit.setEchoMode(QLineEdit.NoEcho)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 16.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 화면 | 'linSet + 버튼'을 수평 Layout으로 묶고, 그것을 linIn 아래에 놓아 Group Box에 수직 Layout을 지정했다(14장). 두 라디오 버튼은 `radioEcho`라는 버튼 그룹에 넣었다(11.6절). `displayText`와 `text()` 버튼은 수평 sizePolicy가 Maximum이라 글자 크기보다 커지지 않고, 남는 자리는 왼쪽의 Label이 차지한다(14.4절). |
| 19\~22 | `linIn`의 네 가지 시그널을 각각 슬롯에 연결해 언제 발생하는지 출력한다. |
| 23\~25 | 버튼 세 개의 `clicked`를 각각 슬롯에 연결한다. |
| 26 | 버튼 그룹의 `buttonClicked`를 슬롯에 연결한다. 두 라디오 버튼 중 어느 것을 눌러도 `change_Echo`가 실행된다. |
| 28\~32 | `editingFinished`와 `returnPressed`는 값을 전달하지 않으므로, 슬롯 안에서 `self.linIn.text()`로 현재 글자를 읽어 함께 출력한다. |
| 34\~38 | `textChanged`와 `textEdited`는 바뀐 뒤의 글자를 전달한다. 슬롯의 `arg` 인자로 받는다. |
| 40\~41 | `self.linSet.text()`로 읽은 글자를 `self.linIn.setText()`로 써 넣는다. <b>입력 칸에서 값을 읽는 기본 방법이 `text()`이다.</b> |
| 43\~47 | 같은 입력 칸의 내용을 `displayText()`와 `text()`로 각각 읽어 Label에 표시한다. |
| 49\~53 | 그룹 시그널이 전달한 버튼 객체(`radiobtn`)가 `radioPass`인지 비교해서 `setEchoMode()`로 echo mode를 바꾼다. |

## 16.5 ⑤ 실행 결과

`linIn`에 ab를 입력하고 Enter를 누른 뒤, `linSet`에 Hi를 입력하고 setText 버튼을 눌렀을 때의 출력입니다.

<b>실행 결과 (터미널 출력)</b>

```text
# linIn 에 'ab' 를 입력
textEdited a
textChanged a
textEdited ab
textChanged ab
# Enter 키
returnPressed ab
editingFinished ab
# linSet 에 'Hi' 를 입력하고 setText 버튼 클릭
editingFinished ab
textChanged Hi
```

- 글자를 하나 칠 때마다 `textEdited`와 `textChanged`가 <b>함께</b> 발생한다.
- Enter를 누르면 `returnPressed`와 `editingFinished`가 발생한다.
- 다른 입력 칸으로 포커스를 옮길 때도 `editingFinished`가 발생한다(Enter 없이도). 출력의 두 번째 `editingFinished ab`가 `linSet`을 클릭한 순간이다.
- setText 버튼으로 코드가 내용을 바꿨을 때는 <b>`textChanged`만</b> 발생한다. 이것이 두 시그널의 차이다.

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex32_lineedit.png" width="250" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex32_lineedit_b.png" width="250" alt="Password 모드에서 secret 입력 후 두 버튼 클릭"><br><sub>Password 모드에서 secret 입력 후 두 버튼 클릭</sub></td>
<td align="center" valign="bottom"><img src="../images/ex32_lineedit_c.png" width="250" alt="NoEcho로 바꾸고 두 버튼 클릭"><br><sub>NoEcho로 바꾸고 두 버튼 클릭</sub></td>
</tr>
</table>

| echo mode | 입력 칸에 보이는 것 | `displayText()` | `text()` |
|---|---|---|---|
| <b>Password</b> | ●●●●●● | ●●●●●● (보이는 그대로) | secret |
| <b>NoEcho</b> | (아무것도 안 보임) | 빈 문자열 | secret |

비밀번호를 확인하는 코드에서는 반드시 `text()`를 써야 합니다. `displayText()`는 화면에 보이는 mask 글자를 돌려줍니다.

## 16.6 InputMask

InputMask는 <b>주어진 형태에 대한 입력만 입력받도록 처리하는 속성</b>입니다. "영문 3자 + 숫자 4자"처럼 자리마다 넣을 수 있는 글자의 종류를 정해 두면, 맞지 않는 글자는 아예 입력되지 않습니다. 코드에서는 `setInputMask('마스크')`입니다.

| Mask 글자 | 의미 | Mask 글자 | 의미 |
|---|---|---|---|
| <b>A</b> | A-Z, a-z <b>반드시</b> 필요 | a | A-Z, a-z 필요 |
| <b>N</b> | A-Z, a-z, 0-9 <b>반드시</b> 필요 | n | A-Z, a-z, 0-9 필요 |
| <b>X</b> | blank 아닌 글자 <b>반드시</b> 필요 | x | blank 아닌 글자 필요 |
| <b>9</b> | 0-9 <b>반드시</b> 필요 | 0 | 0-9 글자 필요 |
| <b>D</b> | 0보다 큰 수 <b>반드시</b> 필요 | d | 0보다 큰 수 필요 |
| <b>H</b> | A-F, a-f, 0-9 <b>반드시</b> 필요 | h | A-F, a-f, 0-9 필요 |
| <b>B</b> | 0-1 <b>반드시</b> 필요 | b | 0-1 필요 |
| <b>#</b> | 0-9, +, - 필요 |   |   |

- Meta Character: `<` 이후 글자 모두 소문자, `>` 이후 글자 모두 대문자
- InputMask 사용 시 valid한 경우만 editingFinished, returnPressed 발생
- `hasAcceptableInput()` 메서드로 입력이 유효한지 체크 가능

> [!TIP]
> <b>더 알아보기 — 표 읽는 법</b>
>
> - <b>'반드시 필요'(대문자 쪽)</b>는 그 자리를 꼭 채워야 한다는 뜻이고, <b>'필요'(소문자 쪽과 0, #)</b>는 그 종류의 글자를 넣을 수 있지만 비워 둬도 된다는 뜻입니다. 예를 들어 `999`는 숫자 세 자리를 다 채워야 유효하고, `000`은 한두 자리만 채워도 유효합니다.
> - 표에 없는 글자(`-`, `.`, 공백 등)는 구분 기호로 그대로 표시됩니다. `999-9999-9999`를 지정하면 입력 칸에 처음부터 `- -`가 보입니다.
> - 예: `'>AAA9999'` → 영문 3자(자동으로 대문자) + 숫자 4자. `axq1234`를 치면 `AXQ1234`가 됩니다(실행해서 확인).

## 16.7 QValidator — 값의 범위와 규칙 검사

"[예제2] 다음 프로그램을 통해 input mask와 validator를 이해하라."

- inputMask는 문자의 간단한 유효성만 판단 가능 (글자의 <i>종류와 자릿수</i>만 본다. "0에서 100 사이"와 같은 조건은 표현할 수 없다.)
- <b>QValidator 클래스</b>: 입력 text의 범위, 정수, 실수 등의 판단을 위한 클래스 (PyQt5.QtGui 모듈)

| 클래스 | 용도 |
|---|---|
| <b>`QIntValidator(최소, 최대, 부모)`</b> | 정수의 범위를 확인하기 위해 사용 |
| <b>`QDoubleValidator(최소, 최대, 허용 소수 자리 수, 부모)`</b> | 실수의 범위를 확인 |
| <b>`QRegExpValidator(정규식, 부모)`</b> | 정규식을 사용하여 문자열의 유효성 판단 |

만든 Validator는 `입력칸.setValidator(validator)`로 입력 칸에 붙입니다.

> [!WARNING]
> <b>주의</b>
>
> <b>InputMask와 Validator 동시 사용은 금지.</b> 한 입력 칸에는 둘 중 하나만 씁니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>유효성 검사(validation)</b> — 입력된 값이 정해진 조건에 맞는지 확인하는 일. validator는 '검사해 주는 것'입니다.
> - <b>정규식(정규 표현식)</b> — 글자의 패턴을 기호로 적는 방법. `[A-Za-z0-9]{6}`은 "영문 대소문자 또는 숫자가 정확히 6개"라는 뜻입니다.

이 예제의 화면은 Form Layout에 여섯 개의 입력 칸이 있고, 확인을 누르면 유효하지 않은 항목을 출력합니다.

| 항목 | 조건 | 이 교재의 구현 |
|---|---|---|
| <b>아이디</b> | AXQ1234 형식 | inputMask `'>AAA9999'` |
| <b>전화번호</b> | 010-1234-5678 | inputMask `'999-9999-9999'` |
| <b>국어점수</b> | 0\~100점 | `QIntValidator(0, 100)` |
| <b>백분위</b> | 0.00 \~ 100.00% | `QDoubleValidator(0.0, 100.0, 2)` |
| <b>비밀번호</b> | 숫자/문자 6자리 | `QRegExpValidator` + 정규식 `[A-Za-z0-9]{6}` |
| <b>IP주소</b> |   | `QRegExpValidator` + 아래의 정규식 |

`.formLayout.labelForField` → 주어진 필드(line edit 객체)와 연결된 label 객체를 리턴. 유효하지 않은 입력 칸의 <i>이름표</i>('국어점수' 등)를 알아내는 데 씁니다.

해당 정규식 해석(IP 주소):

```python
ipRange = "(?:[0-1]?[0-9]?[0-9]|2[0-4][0-9]|25[0-5])"
ipRegex = QRegExp("^" + ipRange + "\\." + ipRange + "\\." + ipRange + "\\." + ipRange + "$")
```

| 부분 | 뜻 |
|---|---|
| <b>`[0-1]?[0-9]?[0-9]`</b> | 0\~199. `[0-9]`는 숫자 한 글자, 뒤의 `?`는 '있어도 되고 없어도 됨' |
| <b>`2[0-4][0-9]`</b> | 200\~249 |
| <b>`25[0-5]`</b> | 250\~255 |
| <b>`\|`</b> | '또는'. 세 경우를 합치면 0\~255가 된다 → `ipRange` |
| <b>`(?: … )`</b> | 여러 경우를 하나로 묶는 괄호 |
| <b>`\\.`</b> | 점(.) 글자 그 자체. 정규식에서 `.`은 '아무 글자'라는 특별한 뜻이라 앞에 `\`를 붙이고, Python 문자열 안이라 `\`를 두 번 쓴다 |
| <b>`^` … `$`</b> | 문자열의 처음과 끝. 앞뒤에 다른 글자가 붙지 못하게 한다 |

🖼️ <b>화면 구성 — ex33_validator / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 320 × 300 · windowTitle: <b>InputMask와 Validator</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;formLayout | 폼 Layout |   |
| │&nbsp;└&nbsp;label | QLabel | 0행 0열 · text: <b>아이디</b> |
| │&nbsp;└&nbsp;linID | QLineEdit | 0행 1열 |
| │&nbsp;└&nbsp;label_2 | QLabel | 1행 0열 · text: <b>전화번호</b> |
| │&nbsp;└&nbsp;linPhone | QLineEdit | 1행 1열 |
| │&nbsp;└&nbsp;label_3 | QLabel | 2행 0열 · text: <b>국어점수</b> |
| │&nbsp;└&nbsp;linScore | QLineEdit | 2행 1열 |
| │&nbsp;└&nbsp;label_4 | QLabel | 3행 0열 · text: <b>백분위</b> |
| │&nbsp;└&nbsp;linPercent | QLineEdit | 3행 1열 |
| │&nbsp;└&nbsp;label_5 | QLabel | 4행 0열 · text: <b>비밀번호</b> |
| │&nbsp;└&nbsp;linPassword | QLineEdit | 4행 1열 |
| │&nbsp;└&nbsp;label_6 | QLabel | 5행 0열 · text: <b>IP주소</b> |
| │&nbsp;└&nbsp;linIP | QLineEdit | 5행 1열 |
| └&nbsp;lblMsg | QLabel | text: <b>invalid 항목 표시</b> |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;horizontalSpacer | Spacer | Horizontal |
| │&nbsp;└&nbsp;btnOK | QPushButton | text: <b>확인</b> |

📄 <b>[ex33_validator / Main.py](../examples/ex33_validator/Main.py)</b>

```python
import sys, subprocess
from PyQt5.QtCore import QRegExp
from PyQt5.QtGui import QIntValidator, QDoubleValidator, QRegExpValidator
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

        # ---------- inputMask : 글자의 '형태'를 정한다 ----------
        self.linID.setInputMask('>AAA9999')              # AXQ1234 형식
        self.linPhone.setInputMask('999-9999-9999')      # 010-1234-5678

        # ---------- validator : 값의 '범위'나 '규칙'을 정한다 ----------
        # 국어 점수 : 0 ~ 100 점 (정수)
        self.linScore.setValidator(QIntValidator(0, 100, self))

        # 백분위 : 0.00 ~ 100.00 % (실수, 소수 둘째 자리까지)
        valDouble = QDoubleValidator(0.0, 100.0, 2, self)
        valDouble.setNotation(QDoubleValidator.StandardNotation)
        self.linPercent.setValidator(valDouble)

        # 비밀번호 : 숫자/문자 6자리
        self.linPassword.setValidator(
            QRegExpValidator(QRegExp('[A-Za-z0-9]{6}'), self))
        self.linPassword.setEchoMode(QLineEdit.Password)

        # IP 주소 : 0 ~ 255 사이의 수 네 개를 점으로 연결
        ipRange = "(?:[0-1]?[0-9]?[0-9]|2[0-4][0-9]|25[0-5])"
        ipRegex = QRegExp("^" + ipRange + "\\." + ipRange
                          + "\\." + ipRange + "\\." + ipRange + "$")
        self.linIP.setValidator(QRegExpValidator(ipRegex, self))

        self.btnOK.clicked.connect(self.btnOK_clicked)

    def btnOK_clicked(self):
        # 확인을 누르면 유효하지 않은 항목의 이름을 모아 출력한다
        invalid = []
        for lin in self.findChildren(QLineEdit):
            if not lin.hasAcceptableInput():
                label = self.formLayout.labelForField(lin)   # 짝이 되는 Label
                invalid.append(label.text())

        if invalid:
            self.lblMsg.setText('invalid : ' + ', '.join(invalid))
        else:
            self.lblMsg.setText('모든 항목이 유효합니다')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 2\~3 | `QRegExp`는 QtCore, 세 Validator는 <b>QtGui</b> 모듈에 있다. |
| 22\~23 | 아이디와 전화번호는 inputMask로 형태를 정한다. |
| 27 | 정수 0\~100만 허용하는 Validator를 만들어 바로 붙인다. 마지막 인자 `self`는 부모이다. |
| 30\~32 | 실수 Validator. `setNotation(QDoubleValidator.StandardNotation)`은 `1e2` 같은 지수 표기를 허용하지 않고 보통의 소수 표기만 받게 한다. |
| 35\~37 | 정규식 Validator. `QRegExp('패턴')`으로 정규식 객체를 만들어 넘긴다. 비밀번호이므로 echoMode도 Password로 했다. |
| 40\~43 | IP 주소 정규식. 한 줄이 길어 괄호 안에서 두 줄로 나누었다. |
| 화면 | 폼 Layout에 '이름표 + 입력 칸'을 여섯 줄 넣었다. 이 Layout의 objectName이 `formLayout`이므로 슬롯에서 `self.formLayout`으로 쓸 수 있다. 확인 버튼 왼쪽에는 Spacer를 넣어 버튼을 오른쪽 끝에 두었다(14.6절). |
| 49\~53 | `findChildren(QLineEdit)`로 모든 입력 칸을 찾아(11.7절), `hasAcceptableInput()`이 False인 것의 이름표를 `labelForField()`로 얻어 리스트에 모은다. |

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex33_validator_a.png" width="262" alt="아무것도 입력하지 않고 확인"><br><sub>아무것도 입력하지 않고 확인</sub></td>
<td align="center" valign="bottom"><img src="../images/ex33_validator_b.png" width="262" alt="국어점수에 150을 입력하고 확인"><br><sub>국어점수에 150을 입력하고 확인</sub></td>
<td align="center" valign="bottom"><img src="../images/ex33_validator_c.png" width="262" alt="95로 고치고 확인"><br><sub>95로 고치고 확인</sub></td>
</tr>
</table>

> [!TIP]
> <b>더 알아보기 — 입력하면서 관찰할 것 (실행해서 확인한 동작)</b>
>
> - <b>아예 입력되지 않는 글자</b>: 국어점수에 영문자, 백분위의 소수 셋째 자리(`99.555` → `99.55`), 비밀번호의 특수 문자와 7번째 글자, IP주소의 마지막 칸을 255보다 크게 만드는 숫자(`…0.300` → `…0.30`).
> - <b>입력은 되지만 유효하지 않은 값</b>: 국어점수 `150`. 세 자리 숫자를 치는 도중일 수 있어 입력 자체는 막지 않지만, `hasAcceptableInput()`은 False입니다. 그래서 <b>확인 버튼에서 한 번 더 검사하는 것</b>이 필요합니다.
> - 빈 칸은 모두 유효하지 않습니다(자리를 '반드시' 채워야 하는 mask, 값이 없는 validator).
> - PyQt6에는 `QRegExp`와 `QRegExpValidator`가 없고, 대신 `QRegularExpression`과 `QRegularExpressionValidator`를 씁니다.

## 16.8 ⑥ 자주 하는 실수

#### ❌ ① 입력 칸의 숫자를 그대로 계산에 쓴다

`text()`가 돌려주는 것은 숫자가 아니라 <b>문자열</b>입니다. `'3' + '5'`는 8이 아니라 `'35'`가 됩니다. `int(self.linScore.text())`나 `float(…)`로 바꿔서 씁니다. 빈 칸이거나 숫자가 아니면 아래 예외가 발생하므로 Validator로 막거나 15장의 `try ~ except`로 처리합니다.

<b>터미널 출력</b>

```text
ValueError: invalid literal for int() with base 10: ''
```

#### ❌ ② 비밀번호를 displayText()로 읽는다

Password 모드에서 `displayText()`는 ●●●● 같은 mask 글자를 돌려줍니다. 실제 입력값은 `text()`입니다.

#### ❌ ③ setText()를 했는데 textEdited 슬롯이 실행되지 않는다

`textEdited`는 사용자가 직접 고칠 때만 발생합니다. 코드에서 바꾼 것까지 알고 싶으면 `textChanged`를 씁니다. 반대로 `textChanged` 슬롯 안에서 같은 입력 칸에 `setText()`를 하면 슬롯이 다시 불리므로 주의합니다.

#### ❌ ④ Enter를 눌러도 returnPressed가 발생하지 않는다

InputMask나 Validator가 있는 입력 칸은 입력이 유효할 때만 `returnPressed`와 `editingFinished`가 발생합니다. 값이 조건에 맞는지 확인합니다.

#### ❌ ⑤ Validator를 QtWidgets에서 import한다

`QIntValidator`, `QDoubleValidator`, `QRegExpValidator`는 `PyQt5.QtGui`에 있습니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - `ex32`의 `linIn`에 `setMaxLength(5)`를 추가하고 여섯 글자를 입력해 보세요.
> - `ex32`에 PasswordEchoOnEdit 라디오 버튼을 추가해 보세요.
> - `ex33`에 '나이(0\~120)' 줄을 추가해 보세요. Designer에서 폼 Layout에 한 줄을 추가하고, Main.py에 Validator를 붙이는 한 줄만 쓰면 됩니다.

> <b>📌 16장 핵심 정리</b>
>
> - QLineEdit는 한 줄 입력 칸이다. `text()`로 읽고 `setText()`로 쓴다. 읽은 값은 문자열이다.
> - `textChanged`는 내용이 바뀌면 항상, `textEdited`는 사용자가 고칠 때만, `returnPressed`는 Enter, `editingFinished`는 Enter 또는 포커스 이동 시 발생한다.
> - echoMode를 Password로 하면 비밀번호 입력 칸이 된다.
> - InputMask는 글자의 형태를, Validator는 값의 범위와 규칙을 제한한다. 둘을 함께 쓰지 않는다. `hasAcceptableInput()`으로 유효한지 확인한다.

===================================================== CH 17

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 15장](ch15_calculator.md) &nbsp;|&nbsp; [17장 →](ch17_qcombobox.md)
