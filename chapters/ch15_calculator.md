[📚 목차](../README.md) &nbsp;|&nbsp; [← 14장](ch14_layout.md) &nbsp;|&nbsp; [16장 →](ch16_qlineedit.md)

# 15장 실습 — 계산기 만들기

> <b>🎯 이 장에서 하는 것</b>
>
> - 격자 Layout으로 버튼을 배치하고 sizePolicy로 크기를 맞추기
> - 버튼 그룹으로 여러 버튼의 시그널을 한 슬롯에서 처리하기 (11장)
> - `eval()`로 수식을 계산하고 `try ~ except`로 오류를 처리하기

## 15.1 과제의 조건

"다음과 같은 계산기를 만들어 보자."

- 수식의 계산은 누른 숫자를 문자열로 연결하여 `eval()` 함수에 전달하여 결과 획득 — `eval(수식 문자열)`: 해당 수식 문자열을 실행해 주는 python 함수
- `try ~ except`를 사용하여 오류 발생 시 label에 오류 메시지 출력
- `<-`: 한 글자 지우기 / `C`: 모두 지우기
- `=`: eval() 함수로 계산. 0으로 나누거나 잘못된 수식 예외 처리

화면은 맨 위에 결과를 보여 주는 표시 창, 그 아래에 버튼들이 격자로 놓여 있습니다. 첫 줄은 `<-`, `C`, `(`, `)`, 그 아래로 숫자와 연산 기호, 오른쪽에 세로로 긴 `=` 버튼이 있습니다.

## 15.2 미리 알아 둘 Python 문법

#### eval()

```python
print(eval('(12+3)*2'))     # 30   : 문자열로 된 수식을 계산해서 결과를 돌려준다
print(eval('7/2'))          # 3.5
```

#### try \~ except → 예외 발생 시 예외 처리를 위해 사용

| 모든 예외 처리 | 특정 예외 처리 | 예외 메시지 받아오기 |
|---|---|---|
| `try:`<br> 실행문<br>`except:`<br> 오류 처리 코드 | `try:`<br> 실행문<br>`except 예외이름:`<br> 오류 처리 코드 | `try:`<br> 실행문<br>`except 예외이름 as 변수:`<br> 오류 처리 코드<br>`except Exception as 변수:`<br> 오류 처리 코드 |

> [!NOTE]
> <b>용어 풀이</b>
>
> - <b>예외(exception)</b> — 프로그램 실행 중에 생기는 오류. 0으로 나누면 `ZeroDivisionError`, 문법에 맞지 않는 수식이면 `SyntaxError`라는 예외가 발생합니다. 처리하지 않으면 프로그램이 오류 메시지를 내며 멈춥니다.
> - <b>예외 처리</b> — `try:` 아래의 코드를 실행하다가 예외가 생기면, 멈추는 대신 `except:` 아래의 코드를 실행하도록 하는 것. `Exception`은 거의 모든 예외를 통틀어 가리키는 이름입니다.

## 15.3 설계

#### 격자 배치

<table>
<tr><th></th><th>0열</th><th>1열</th><th>2열</th><th>3열</th><th>4열</th></tr>
<tr><td><b>0행</b></td><td>&lt;-</td><td>C</td><td>(</td><td>)</td><td></td></tr>
<tr><td><b>1행</b></td><td>7</td><td>8</td><td>9</td><td>/</td><td rowspan="4">=<br>(4행 병합)</td></tr>
<tr><td><b>2행</b></td><td>4</td><td>5</td><td>6</td><td>*</td></tr>
<tr><td><b>3행</b></td><td>1</td><td>2</td><td>3</td><td>+</td></tr>
<tr><td><b>4행</b></td><td colspan="2">0 (2열 병합)</td><td>.</td><td>-</td></tr>
</table>

#### 시그널/슬롯

| 송신자 | 시그널 | 슬롯 | 하는 일 |
|---|---|---|---|
| <b>keyGroup (숫자·기호 버튼 17개의 버튼 그룹)</b> | `buttonClicked` | `key_clicked` | 누른 버튼의 글자를 수식 문자열 뒤에 붙인다 |
| <b>btnBack (&lt;-)</b> | `clicked` | `back_clicked` | 마지막 한 글자를 지운다 |
| <b>btnClear (C)</b> | `clicked` | `clear_clicked` | 수식을 모두 지운다 |
| <b>btnEqual (=)</b> | `clicked` | `equal_clicked` | 수식을 계산하고 예외를 처리한다 |

숫자와 기호 버튼은 "자기 글자를 수식에 붙인다"는 똑같은 일을 합니다. 17개의 슬롯을 만드는 대신, 11.6절의 버튼 그룹으로 묶어 슬롯 하나에서 `button.text()`로 처리합니다.

## 15.4 전체 코드

🖼️ <b>화면 구성 — ex31_calculator / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 446 × 320 · windowTitle: <b>계산기</b> · 버튼 그룹: <b>keyGroup</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;lblDisplay | QLabel | text: <b>0</b> |
| └&nbsp;gridLayout | 격자 Layout |   |
| │&nbsp;└&nbsp;btnLParen | QPushButton | 0행 2열 · text: <b>(</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btnRParen | QPushButton | 0행 3열 · text: <b>)</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btn7 | QPushButton | 1행 0열 · text: <b>7</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btn8 | QPushButton | 1행 1열 · text: <b>8</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btn9 | QPushButton | 1행 2열 · text: <b>9</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btnDiv | QPushButton | 1행 3열 · text: <b>/</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btn4 | QPushButton | 2행 0열 · text: <b>4</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btn5 | QPushButton | 2행 1열 · text: <b>5</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btn6 | QPushButton | 2행 2열 · text: <b>6</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btnMul | QPushButton | 2행 3열 · text: <b>\*</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btn1 | QPushButton | 3행 0열 · text: <b>1</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btn2 | QPushButton | 3행 1열 · text: <b>2</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btn3 | QPushButton | 3행 2열 · text: <b>3</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btnPlus | QPushButton | 3행 3열 · text: <b>+</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btn0 | QPushButton | 4행 0열 (2열 병합) · text: <b>0</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btnDot | QPushButton | 4행 2열 · text: <b>.</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btnMinus | QPushButton | 4행 3열 · text: <b>-</b> · 버튼 그룹: <b>keyGroup</b> |
| │&nbsp;└&nbsp;btnBack | QPushButton | 0행 0열 · text: <b>&lt;-</b> |
| │&nbsp;└&nbsp;btnClear | QPushButton | 0행 1열 · text: <b>C</b> |
| │&nbsp;└&nbsp;btnEqual | QPushButton | 1행 4열 (4행 병합) · text: <b>=</b> |

📄 <b>[ex31_calculator / Main.py](../examples/ex31_calculator/Main.py)</b>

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

        self.expr = ''                      # 지금까지 누른 수식 문자열

        # ---------- 표시 창 ----------
        self.lblDisplay.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.lblDisplay.setMinimumHeight(50)
        self.lblDisplay.setStyleSheet(
            'background-color: white; border: 1px solid gray;'
            'font: 16pt; padding: 4px;')

        # ---------- 버튼 ----------
        # 모든 버튼이 창 크기에 맞춰 가로, 세로로 늘어나게 한다
        for btn in self.findChildren(QPushButton):
            btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # ---------- 시그널/슬롯 연결 ----------
        # 수식에 들어가는 버튼 17개는 Designer에서 keyGroup 으로 묶어 두었다
        self.keyGroup.buttonClicked.connect(self.key_clicked)
        self.btnBack.clicked.connect(self.back_clicked)
        self.btnClear.clicked.connect(self.clear_clicked)
        self.btnEqual.clicked.connect(self.equal_clicked)

    def show_expr(self):
        if self.expr:
            self.lblDisplay.setText(self.expr)
        else:
            self.lblDisplay.setText('0')

    def key_clicked(self, button):
        self.expr = self.expr + button.text()     # 누른 글자를 뒤에 붙인다
        self.show_expr()

    def back_clicked(self):
        self.expr = self.expr[:-1]                # 마지막 한 글자 지우기
        self.show_expr()

    def clear_clicked(self):
        self.expr = ''                            # 모두 지우기
        self.show_expr()

    def equal_clicked(self):
        try:
            result = eval(self.expr)              # 수식 문자열을 계산한다
            self.expr = str(result)
            self.show_expr()
        except ZeroDivisionError:
            self.lblDisplay.setText('0으로 나눌 수 없습니다')
            self.expr = ''
        except Exception as e:
            print('오류 :', e)
            self.lblDisplay.setText('잘못된 수식입니다')
            self.expr = ''


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 15.5 코드 해설

| 줄 | 설명 |
|---|---|
| 화면 | 버튼 20개를 Designer에서 15.3절의 표대로 놓고 <b>격자형 배치</b>를 한다. 구성표의 "4행 0열 (2열 병합)"은 4행 0열에서 시작해 두 칸을 차지한다는 뜻으로, Designer에서 버튼의 가장자리를 옆 칸까지 끌면 된다. 수식에 들어가는 버튼 17개는 선택해서 <b>단추 그룹에 할당</b>하고 그룹 이름을 `keyGroup`으로 한다(11.6절). 동작이 다른 `<-`, `C`, `=` 세 버튼은 그룹에 넣지 않는다. 마지막으로 Main Window에 <b>수직으로 배치</b>를 지정해 표시 창을 위에, 격자를 아래에 둔다. |
| 20 | 지금까지 누른 수식을 담는 문자열. 처음에는 빈 문자열이다. |
| 23\~27 | 표시 창 Label. 오른쪽 정렬하고 styleSheet로 흰 배경·테두리·글꼴을 준다. `setMinimumHeight(50)`은 높이가 50보다 작아지지 않게 한다. |
| 31\~32 | `findChildren(QPushButton)`(11.7절)으로 창 안의 버튼을 모두 찾아, 가로·세로 정책을 Expanding으로 바꾼다. 창 크기에 맞춰 칸을 꽉 채우게 하는 것이다(14.4절). 이것이 없으면 `=` 버튼이 4행을 차지해도 얇게 보인다. Designer에서 버튼을 모두 선택하고 sizePolicy를 바꿔도 같다. |
| 36\~39 | 15.3절의 표를 그대로 옮긴 연결 네 줄. |
| 41\~45 | 수식 문자열을 표시 창에 보여 주는 보조 함수. 비어 있으면 0을 보여 준다. |
| 47\~49 | 그룹 시그널이 전달한 버튼 객체에서 글자를 읽어 수식 뒤에 붙인다. |
| 51\~53 | `self.expr[:-1]`은 "마지막 한 글자를 뺀 나머지"를 뜻하는 문자열 자르기(슬라이싱)이다. |
| 59\~63 | `eval()`로 계산한다. 결과는 숫자이므로 `str()`로 문자열로 바꿔 다시 수식에 넣는다. 그래서 결과에 이어서 계산할 수 있다. |
| 64\~66 | <b>특정 예외 처리.</b> 0으로 나누었을 때만 실행된다. |
| 67\~70 | <b>그 밖의 모든 예외 처리 + 예외 메시지 받아오기.</b> `3+*`처럼 잘못된 수식일 때 실행된다. 변수 `e`에 예외의 내용이 담겨 있어 터미널에 출력한다. |

## 15.6 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex31_calculator_a.png" width="199" alt="( 1 2 + 3 ) * 2 를 누른 뒤"><br><sub>( 1 2 + 3 ) * 2 를 누른 뒤</sub></td>
<td align="center" valign="bottom"><img src="../images/ex31_calculator_b.png" width="199" alt="= 을 누른 뒤"><br><sub>= 을 누른 뒤</sub></td>
<td align="center" valign="bottom"><img src="../images/ex31_calculator_c.png" width="199" alt="7 / 0 = (0으로 나눔)"><br><sub>7 / 0 = (0으로 나눔)</sub></td>
<td align="center" valign="bottom"><img src="../images/ex31_calculator_d.png" width="199" alt="3 + = (잘못된 수식)"><br><sub>3 + = (잘못된 수식)</sub></td>
</tr>
</table>

잘못된 수식(`3+`)에서 `=`을 눌렀을 때 터미널에는 예외 메시지가 출력됩니다. 프로그램은 멈추지 않고 계속 쓸 수 있습니다.

<b>실행 결과 (터미널 출력)</b>

```text
오류 : invalid syntax (<string>, line 1)
```

> [!WARNING]
> <b>주의 — eval()은 조심해서 써야 합니다</b>
>
> `eval()`은 수식뿐 아니라 <b>어떤 Python 코드든</b> 실행합니다. 이 계산기는 버튼으로만 글자가 들어오므로 괜찮지만, 사용자가 키보드로 자유롭게 입력한 글자나 인터넷에서 받은 글자를 `eval()`에 넘기면 위험한 코드가 실행될 수 있습니다. 연습용으로만 쓰고, 실제 프로그램에서는 입력을 엄격히 제한해야 합니다.

> [!IMPORTANT]
> <b>도전 과제</b>
>
> 1. `try ~ except`를 지우고 `7/0=`을 눌러 보세요. 어떤 일이 일어나나요?
> 2. 나머지를 구하는 `%` 버튼을 추가해 보세요. Designer에서 버튼을 격자의 빈칸(0행 4열)에 놓고 `keyGroup`에 넣기만 하면 됩니다. Main.py는 고칠 필요가 없습니다. 왜 그럴까요?
> 3. 연산 기호 버튼만 다른 배경색이 되게 styleSheet를 지정해 보세요.
> 4. 결과가 `6.0`처럼 나올 때 `6`으로 보이게 고쳐 보세요. (힌트: `result == int(result)`)
> 5. 표시 창을 6장의 QLabel 대신 7장의 QLCDNumber로 바꾸면 어떤 점이 불편한가요?

> <b>📌 15장 핵심 정리</b>
>
> - 격자 Layout에서는 Widget 하나가 여러 칸(행·열 병합)을 차지하게 할 수 있다.
> - 같은 일을 하는 버튼들은 버튼 그룹으로 묶어 슬롯 하나에서 처리한다.
> - `try ~ except`로 예외를 처리하면 오류가 나도 프로그램이 멈추지 않는다.

===================================================== CH 16

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 14장](ch14_layout.md) &nbsp;|&nbsp; [16장 →](ch16_qlineedit.md)
