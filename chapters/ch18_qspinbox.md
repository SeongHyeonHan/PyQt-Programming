[📚 목차](../README.md) &nbsp;|&nbsp; [← 17장](ch17_qcombobox.md) &nbsp;|&nbsp; [19장 →](ch19_slider-dial-scrollbar.md)

# 18장 QSpinBox, QDoubleSpinBox — 숫자 입력 칸

## 18.1 ① 역할과 사용 목적

<b>QLineEdit와 버튼을 붙여 놓은 형태 → 버튼을 이용하여 숫자의 크기 변경</b>

- QSpinBox: 정수 값을 입력
- QDoubleSpinBox: 실수 값을 입력

오른쪽의 위·아래 화살표를 누르거나 키보드의 ↑ ↓ 키, 또는 직접 숫자를 쳐서 값을 바꿉니다. 범위 밖의 값이나 글자는 입력되지 않고, 읽은 값이 처음부터 <b>숫자</b>이므로 16장처럼 `int()`로 바꿀 필요가 없습니다. 수량, 나이, 연도, 비율처럼 숫자만 받으면 되는 곳에 QLineEdit + Validator보다 간편합니다.

## 18.2 ② 주요 속성과 함수

| 속성 | 내용 | 코드에서 쓰는 함수 |
|---|---|---|
| <b>suffix, prefix</b> | 숫자 앞뒤로 붙인 접미/접두사 → 2019년, No.1, AXQ1234 | `setSuffix('년')`, `setPrefix('No.')` |
| <b>minimum, maximum</b> | SpinBox의 최소/최대 값 | `setRange(최소, 최대)`<br>기본값은 0 / 99 (실수는 99.99) |
| <b>singleStep</b> | 버튼 클릭 시 증가/감소 값 | `setSingleStep(10)` |
| <b>value</b> | 초기에 보여 줄 값 | `setValue(값)`, `value()` |
| <b>decimals</b> | DoubleSpinBox에서 소수점 아래 자리 수 | `setDecimals(2)` (기본값 2) |
| <b>wrapping</b> | 버튼을 누를 때 max 도달 시 min으로 순환할지 여부 | `setWrapping(True)` |

속성 이름은 끝에 s가 붙은 `decimals`입니다.

| 시그널 / 함수 | 내용 |
|---|---|
| <b>`valueChanged(int)`<br>`valueChanged(float)`</b> | 값이 바뀔 때 발생. QSpinBox는 정수, QDoubleSpinBox는 실수를 전달한다. |
| <b>`value()`</b> | 현재 값을 <b>숫자</b>로 돌려준다 (접두사·접미사 제외) |
| <b>`text()`</b> | 화면에 보이는 글자를 접두사·접미사까지 포함해 돌려준다 |

## 18.3 ③ 코드 예제

🖼️ <b>화면 구성 — ex35_spinbox / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 300 × 190 · windowTitle: <b>QSpinBox 연습</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;formLayout | 폼 Layout |   |
| │&nbsp;└&nbsp;label | QLabel | 0행 0열 · text: <b>suffix</b> |
| │&nbsp;└&nbsp;spnYear | QSpinBox | 0행 1열 |
| │&nbsp;└&nbsp;label_2 | QLabel | 1행 0열 · text: <b>prefix, wrapping</b> |
| │&nbsp;└&nbsp;spnNo | QSpinBox | 1행 1열 |
| │&nbsp;└&nbsp;label_3 | QLabel | 2행 0열 · text: <b>singleStep</b> |
| │&nbsp;└&nbsp;spnStep | QSpinBox | 2행 1열 |
| │&nbsp;└&nbsp;label_4 | QLabel | 3행 0열 · text: <b>QDoubleSpinBox</b> |
| │&nbsp;└&nbsp;dspnRate | QDoubleSpinBox | 3행 1열 |
| └&nbsp;lblMsg | QLabel | text: <b>값을 바꿔 보세요</b> |

📄 <b>[ex35_spinbox / Main.py](../examples/ex35_spinbox/Main.py)</b>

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

        # (1) 접미사(suffix) : 2019년
        self.spnYear.setRange(2000, 2030)          # minimum, maximum
        self.spnYear.setValue(2019)
        self.spnYear.setSuffix('년')

        # (2) 접두사(prefix) + wrapping : No.1 ~ No.5 를 순환
        self.spnNo.setRange(1, 5)
        self.spnNo.setPrefix('No.')
        self.spnNo.setWrapping(True)

        # (3) singleStep : 한 번에 10씩 변한다
        self.spnStep.setRange(0, 100)
        self.spnStep.setSingleStep(10)

        # (4) 실수 입력 : 소수 둘째 자리까지, 0.25씩
        self.dspnRate.setRange(0.0, 10.0)
        self.dspnRate.setDecimals(2)
        self.dspnRate.setSingleStep(0.25)
        self.dspnRate.setValue(1.5)

        self.spnYear.valueChanged.connect(self.value_changed)
        self.spnNo.valueChanged.connect(self.value_changed)
        self.spnStep.valueChanged.connect(self.value_changed)
        self.dspnRate.valueChanged.connect(self.value_changed)

    def value_changed(self, value):
        self.lblMsg.setText('바뀐 값 : {}'.format(value))
        print('value :', value, '/ text :', self.sender().text())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 18.4 ④ 코드 해설

| 줄 | 설명 |
|---|---|
| 20\~22 | 범위 2000\~2030, 처음 값 2019, 접미사 '년'. <b>`setRange()`를 `setValue()`보다 먼저</b> 써야 한다(18.6절). |
| 25\~27 | 접두사 'No.'와 wrapping. 5에서 위 화살표를 누르면 1로, 1에서 아래 화살표를 누르면 5로 돌아간다. |
| 30\~31 | 화살표를 한 번 누를 때 10씩 변한다. |
| 34\~37 | 실수용 QDoubleSpinBox. 소수 둘째 자리까지 표시하고 0.25씩 변한다. |
| 39\~42 | 네 SpinBox의 `valueChanged`를 한 슬롯에 연결한다. |
| 44\~46 | 슬롯은 바뀐 값을 `value`로 받는다. `self.sender()`는 <b>이 슬롯을 실행시킨 시그널을 보낸 객체</b>를 돌려주므로, 어느 SpinBox가 바뀌었는지 알 수 있다. 그 SpinBox의 `text()`를 출력해 `value()`와 비교한다. |

## 18.5 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex35_spinbox.png" width="300" alt="처음 화면"><br><sub>처음 화면</sub></td>
<td align="center" valign="bottom"><img src="../images/ex35_spinbox_b.png" width="300" alt="연도 ↑ · 번호 ↓ · 10단계 ↑ · 실수 ↑ 를 한 번씩"><br><sub>연도 ↑ · 번호 ↓ · 10단계 ↑ · 실수 ↑ 를 한 번씩</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
value : 2020 / text : 2020년
value : 5 / text : No.5
value : 10 / text : 10
value : 1.75 / text : 1.75
```

두 번째 줄을 보면 No.1에서 아래 화살표를 눌렀더니 5가 되었습니다(wrapping). `value`는 숫자 5이고 `text`는 접두사가 붙은 `No.5`입니다.

## 18.6 ⑥ 자주 하는 실수

#### ❌ ① setValue(2019)를 했는데 99가 표시된다

기본 범위가 0\~99이기 때문입니다. 범위를 벗어난 값은 가장 가까운 끝 값으로 바뀝니다. `setRange()`로 범위를 먼저 넓힌 뒤 `setValue()`를 합니다. Designer에서도 maximum을 먼저 고친 다음 value를 입력합니다.

#### ❌ ② 계산에 text()를 쓴다

`text()`는 '2020년'처럼 접미사가 붙은 문자열입니다. 계산에는 숫자를 돌려주는 `value()`를 씁니다.

#### ❌ ③ QSpinBox에 소수를 넣으려고 한다

QSpinBox는 정수 전용입니다. 소수가 필요하면 QDoubleSpinBox를 쓰고 `setDecimals()`로 자릿수를 정합니다.

> <b>📌 18장 핵심 정리</b>
>
> - QSpinBox는 정수, QDoubleSpinBox는 실수를 화살표 버튼으로 입력받는다.
> - 범위(minimum/maximum), 증감 폭(singleStep), 접두·접미사(prefix/suffix), 순환(wrapping)을 정할 수 있다.
> - 값은 `value()`(숫자)로 읽고, 바뀌면 `valueChanged`가 발생한다.

===================================================== CH 19

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 17장](ch17_qcombobox.md) &nbsp;|&nbsp; [19장 →](ch19_slider-dial-scrollbar.md)
