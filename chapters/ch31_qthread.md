[📚 목차](../README.md) &nbsp;|&nbsp; [← 30장](ch30_subclassing.md) &nbsp;|&nbsp; [32장 →](ch32_camera.md)

# 31장 QThread — 화면을 멈추지 않고 일하기

> <b>🎯 이 장에서 배우는 것</b>
>
> - 스레드가 필요한 이유 — 오래 걸리는 일을 하면 화면이 멈추는 문제
> - QThread를 물려받아 run()을 재구현하고 start()로 시작하는 방법
> - 스레드가 한 일을 시그널로 Main Window에 알리는 방법
> - 스레드를 안전하게 멈추고 프로그램을 끝내는 방법

## 31.1 ① 역할과 사용 목적

28장에서 본 것처럼 PyQt 프로그램은 event loop가 Event를 하나씩 꺼내 처리하면서 돌아갑니다. 슬롯이 실행되는 동안에는 event loop가 다음 Event를 꺼내지 못합니다. 그래서 슬롯 안에서 오래 걸리는 일을 하면 그동안 <b>창 전체가 멈춥니다</b>. 버튼도 눌리지 않고, 화면도 다시 그려지지 않고, 창을 옮길 수도 없습니다.

```python
import time

def start_click(self):
    while True:                     # 이렇게 쓰면 안 된다
        time.sleep(1)               # 1초 쉬는 동안 event loop 도 멈춘다
        self.toggle_led()           # 화면을 바꿔도 다시 그려질 틈이 없다
```

"1초마다 LED를 깜빡이게 한다", "카메라 영상을 계속 읽어 온다"처럼 <b>계속 되풀이되거나 오래 걸리는 일</b>은 화면을 담당하는 흐름과 따로 떼어 내야 합니다. 그 '따로 도는 흐름'이 스레드입니다.

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>스레드(thread)</b> — 한 프로그램 안에서 동시에 진행되는 실행 흐름 하나. 프로그램은 처음에 스레드 하나로 시작하고, 필요하면 더 만들 수 있습니다.
>
> <b>메인 스레드(GUI 스레드)</b> — 프로그램이 시작될 때부터 있는 스레드. `app.exec_()`의 event loop가 여기에서 돌고, 모든 Widget은 이 스레드에서만 다뤄야 합니다.
>
> <b>작업 스레드(worker thread)</b> — 오래 걸리는 일을 맡기려고 따로 만든 스레드.

`QThread`는 <b>프로그램 내 하나의 스레드를 관리</b>하는 class입니다.

## 31.2 ② 주요 함수와 시그널

<table>
<tr><th>구분</th><th>함수</th><th>내용</th></tr>
<tr><td>Public Slots</td><td><b>start()</b></td><td><code>run()</code>이 호출되어 스레드가 시작됨. 이미 실행 중이면 아무 일도 하지 않는다</td></tr>
<tr><td>Protected Functions</td><td><b>virtual run()</b></td><td>스레드의 시작 함수. 스레드의 목적에 맞게 <b>재구현하여 사용</b>함. <code>run()</code>이 끝나면 스레드도 끝난다</td></tr>
<tr><td rowspan="5">그 밖에 자주 쓰는 것</td><td><b>msleep(ms)</b></td><td>지금 스레드를 ms 밀리초 동안 쉬게 한다. <code>sleep(초)</code>도 있다</td></tr>
<tr><td><b>isRunning()</b></td><td>스레드가 실행 중이면 True</td></tr>
<tr><td><b>isFinished()</b></td><td>스레드가 끝났으면 True</td></tr>
<tr><td><b>wait()</b></td><td>스레드가 완전히 끝날 때까지 기다린다</td></tr>
<tr><td><b>started(), finished()</b></td><td>시그널. 스레드가 시작됐을 때 / 끝났을 때 발생</td></tr>
</table>

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>virtual(가상 함수)</b> — "물려받은 클래스에서 다시 만들어 쓰라고 준비해 둔 함수"라는 C++ 용어. 28장의 event handler도 가상 함수입니다. Python에서는 같은 이름의 메서드를 만들면 됩니다.
>
> <b>Protected</b> — 클래스 바깥에서 직접 부르지 말고 클래스 안(물려받은 클래스 포함)에서만 쓰라는 뜻. 그래서 `run()`은 우리가 직접 부르지 않고 `start()`를 통해 불리게 합니다.

## 31.3 ③ 사용법 — 세 단계

1. <b>스레드 class 만들기</b> — `QThread`를 상속받은 class를 만들고, 스레드가 할 일을 `run()`에 쓴다.
2. <b>시그널로 알리기</b> — 스레드가 Main Window에 알릴 것이 있으면 사용자 정의 시그널(27장)을 만들어 `emit()`한다.
3. <b>Main에서 생성·연결·시작</b> — 스레드 객체를 만들고, 시그널을 슬롯에 연결하고, `start()`를 부른다.

> [!WARNING]
> <b>주의 — 작업 스레드에서 Widget을 직접 건드리지 않는다</b>
>
> Widget은 메인 스레드에서만 다뤄야 합니다. `run()` 안에서 `label.setText()`나 `setStyleSheet()`를 직접 부르면 화면이 깨지거나 프로그램이 갑자기 꺼질 수 있습니다. 작업 스레드는 <b>시그널만 내보내고</b>, 화면을 바꾸는 일은 그 시그널에 연결된 Main Window의 슬롯이 합니다. 다른 스레드에서 보낸 시그널은 Qt가 메인 스레드의 event queue에 넣어 주므로, 슬롯은 메인 스레드에서 안전하게 실행됩니다.

<p align="center">
<img src="../images/fig08.png" width="810" alt="작업 스레드는 시그널로 알리고, 화면은 메인 스레드의 슬롯이 바꾼다.">
<br><sub>작업 스레드는 시그널로 알리고, 화면은 메인 스레드의 슬롯이 바꾼다.</sub>
</p>

## 31.4 ③ 코드 예제 — 1초마다 깜빡이는 LED

"[예제 1] QThread를 이용하여 스레드를 구현하고 동작을 파악하라."

### 1. 화면 디자인

- `lblRedLED` → ON 시 적색, OFF 시 흑색
- `btnStart` → 클릭 시 LED를 1초 간격으로 ON/OFF
- `btnStop` → 클릭 시 LED ON/OFF 멈춤

🖼️ <b>화면 구성 — ex52_thread_led / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 260 × 230 · windowTitle: <b>MainWindow</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;lblRedLED | QLabel | styleSheet: `background-color: black` |
| └&nbsp;horizontalLayout | 수평 Layout |   |
| │&nbsp;└&nbsp;btnStart | QPushButton | text: <b>start</b> |
| │&nbsp;└&nbsp;btnStop | QPushButton | text: <b>stop</b> |

파일은 세 개입니다.

```text
ex52_thread_led/
 ├─ Main.py         ← Main Window (스레드 생성, 시그널/슬롯 연결)
 ├─ mythread.py     ← QThread 를 상속받은 MyThread 클래스
 └─ gui.ui
```

### 2\~3. 스레드 생성 — mythread.py

`mythread.py` 파일을 만들고 QThread를 상속받은 `MyThread` class를 생성한 뒤, 필요한 변수와 메서드를 만듭니다.

| 이름 | 역할 |
|---|---|
| <b>running</b> | Thread 동작 상태를 파악하기 위한 인스턴스 변수 |
| <b>run()</b> | Thread를 구동시키는 메서드 |
| <b>stop()</b> | Thread를 정지시키는 메서드 |
| <b>is_running()</b> | Thread가 동작 중인지 판단하는 메서드 |
| <b>send_command(int) 시그널</b> | Main에 Thread의 동작 완료를 알려 주기 위한 시그널 |

📄 <b>[ex52_thread_led / mythread.py](../examples/ex52_thread_led/mythread.py)</b>

```python
from PyQt5.QtCore import QThread, pyqtSignal


class MyThread(QThread):
    send_command = pyqtSignal(int)

    def __init__(self):
        super().__init__()
        self.running = False

    def run(self):
        cnt = 0
        self.running = True

        while self.running:
            self.msleep(100)
            if cnt == 10:
                cnt = 0
                self.send_command.emit(1)
            cnt += 1

    def stop(self):
        self.running = False

    def is_running(self):
        return self.running
```

### 4. Main.py에서 할 일

| 이름 | 역할 |
|---|---|
| <b>\_\_init\_\_</b> | Thread 생성 및 시그널/슬롯 연결 |
| <b>handle_command()</b> | Thread 시그널을 받아 label 토글 |
| <b>start_click()</b> | start 버튼 누를 시 thread 구동 |
| <b>stop_click()</b> | stop 버튼 누를 시 thread 멈춤 |
| <b>closeEvent()</b> | 창을 닫을 때 thread를 멈추고 끝나기를 기다림 |

📄 <b>[ex52_thread_led / Main.py](../examples/ex52_thread_led/Main.py)</b>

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
from mythread import MyThread


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.toggle = 0

        # Thread 생성 및 시그널 슬롯 연결
        self.mythread = MyThread()
        self.mythread.send_command.connect(self.handle_command)

        self.btnStart.clicked.connect(self.start_click)
        self.btnStop.clicked.connect(self.stop_click)

    def handle_command(self, cmd):
        print(f"handle_command {cmd}")
        if cmd == 1:
            self.toggle ^= 1
            if self.toggle:
                self.lblRedLED.setStyleSheet("background-color: red")
            else:
                self.lblRedLED.setStyleSheet("background-color: black")

    def start_click(self):
        print('start')
        if self.mythread.is_running():
            print("already started")
            return
        self.mythread.start()

    def stop_click(self):
        print('stop')
        self.mythread.stop()

    def closeEvent(self, event):
        # 창을 닫기 전에 스레드를 멈추고, 완전히 끝날 때까지 기다린다
        self.mythread.stop()
        self.mythread.wait()
        event.accept()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

## 31.5 ④ 코드 해설

### mythread.py

| 줄 | 설명 |
|---|---|
| 1 | `QThread`와 `pyqtSignal`은 모두 `PyQt5.QtCore`에 있다. |
| 4 | `QThread`를 물려받는다(30장의 subclassing). |
| 5 | 정수 하나를 전달하는 사용자 정의 시그널. 27장처럼 <b>클래스 변수</b>로 만든다. |
| 7\~9 | 상위 클래스의 `__init__`을 부르고, `running`을 False(멈춰 있음)로 시작한다. |
| 11 | `run()` 재구현. `start()`를 부르면 <b>새 스레드에서</b> 이 메서드가 실행된다. |
| 12\~13 | 횟수를 셀 `cnt`를 0으로 하고, `running`을 True로 바꾼다. |
| 15 | `running`이 True인 동안 되풀이한다. 바깥에서 `stop()`으로 False로 바꾸면 다음 바퀴에서 반복이 끝나고, `run()`이 끝나면서 스레드도 끝난다. |
| 16 | `msleep(100)` — 100 ms(0.1초) 쉰다. 쉬는 것은 이 작업 스레드뿐이므로 화면은 멈추지 않는다. |
| 17\~19 | 10번 쉬었으면(100 ms × 10 = 1000 ms = 1초) `cnt`를 0으로 되돌리고 `send_command` 시그널에 1을 실어 보낸다. |
| 20 | 한 바퀴 돌 때마다 `cnt`를 1 올린다. |
| 22\~26 | `stop()`은 `running`을 False로 바꾸기만 하고, `is_running()`은 그 값을 돌려준다. |

> [!TIP]
> <b>더 알아보기 — 왜 1초를 한 번에 쉬지 않고 0.1초씩 열 번 쉴까?</b>
>
> `msleep(1000)`으로 한 번에 쉬면, 쉬는 중에는 `running`을 확인하지 못하므로 stop을 눌러도 최대 1초 뒤에야 멈춥니다. 0.1초씩 나눠 쉬면 늦어도 0.1초 안에 멈춥니다. 스레드를 빨리 멈출 수 있게 하려면 <b>짧게 쉬고 자주 확인</b>합니다.

### Main.py

| 줄 | 설명 |
|---|---|
| 12 | `mythread.py`에서 `MyThread` class를 가져온다. |
| 19 | LED가 켜져 있는지(1) 꺼져 있는지(0)를 기억할 변수. |
| 22 | 스레드 <b>객체</b>를 만든다. 아직 스레드가 돌기 시작한 것은 아니다. `self.`을 붙여 Form이 살아 있는 동안 계속 가지고 있게 한다. |
| 23 | 스레드의 `send_command` 시그널을 `handle_command` 슬롯에 연결한다. |
| 28 | 슬롯은 시그널이 보낸 정수를 `cmd`로 받는다. |
| 31 | `self.toggle ^= 1` — `^`는 XOR 연산자이다. 1과 XOR하면 0은 1로, 1은 0으로 바뀌므로 값이 뒤집힌다. |
| 32\~35 | 1이면 적색, 0이면 흑색으로 styleSheet를 바꾼다. Widget을 바꾸는 일은 이렇게 <b>메인 스레드의 슬롯에서</b> 한다. |
| 39\~41 | 이미 돌고 있으면 메시지만 출력하고 돌아간다. |
| 42 | `start()` — 새 스레드가 만들어지고 그 안에서 `run()`이 실행된다. `start()` 자체는 바로 돌아오므로 화면이 멈추지 않는다. |
| 46 | `stop()`으로 `running`을 False로 바꾼다. LED는 그때의 상태로 멈춘다. |
| 48\~52 | 28장의 `closeEvent`. 창을 닫기 전에 스레드를 멈추고 `wait()`로 완전히 끝나기를 기다린 다음 닫는다(31.7절 ③). |

## 31.6 ⑤ 실행 결과

<table align="center">
<tr>
<td align="center" valign="bottom"><img src="../images/ex52_thread_led.png" width="256" alt="처음 화면 (OFF)"><br><sub>처음 화면 (OFF)</sub></td>
<td align="center" valign="bottom"><img src="../images/ex52_thread_led_on.png" width="256" alt="start를 누르고 약 1초 뒤 (ON · 적색)"><br><sub>start를 누르고 약 1초 뒤 (ON · 적색)</sub></td>
<td align="center" valign="bottom"><img src="../images/ex52_thread_led_off.png" width="256" alt="다시 1초 뒤 (OFF · 흑색)"><br><sub>다시 1초 뒤 (OFF · 흑색)</sub></td>
</tr>
</table>

<b>실행 결과 (터미널 출력)</b>

```text
# start 클릭
start
handle_command 1
# start 를 한 번 더 클릭
start
already started
handle_command 1
handle_command 1
# stop 클릭
stop
  (1초가 지나도 더 이상 handle_command 가 나오지 않는다)
# start 클릭 (다시 시작)
start
handle_command 1
# 창 닫기
  스레드 종료 : True
```

- start를 누르면 약 1초마다 `handle_command 1`이 출력되고 LED가 적색 ↔ 흑색으로 바뀝니다.
- LED가 깜빡이는 중에도 버튼이 바로 눌리고 창을 옮길 수 있습니다. 반복문이 작업 스레드에서 돌기 때문입니다.
- 도는 중에 start를 또 누르면 `already started`만 출력됩니다.
- stop을 누르면 더 이상 시그널이 오지 않고, 다시 start를 누르면 `run()`이 처음부터 다시 실행됩니다. 끝난 스레드 객체는 `start()`로 다시 시작할 수 있습니다.

## 31.7 ⑥ 자주 하는 실수

#### ❌ ① start() 대신 run()을 직접 부른다

`self.mythread.run()`은 새 스레드를 만들지 않고 <b>메인 스레드에서</b> 반복문을 그냥 실행합니다. 31.1절의 잘못된 코드와 같아져 창이 멈춥니다. 반드시 `start()`를 부릅니다.

#### ❌ ② run() 안에서 Widget을 직접 바꾼다

스레드에 Label을 넘겨 `run()` 안에서 `setStyleSheet()`를 부르는 식입니다. 잠깐은 되는 것처럼 보여도 화면이 깨지거나 프로그램이 꺼집니다. 시그널을 보내고 슬롯에서 바꿉니다.

#### ❌ ③ QThread: Destroyed while thread is still running

스레드가 도는 중에 스레드 객체가 없어지면 나오는 메시지이고, 프로그램이 비정상 종료됩니다. 두 가지 경우에 생깁니다. 첫째, 스레드를 `self.` 없이 지역 변수(`t = MyThread()`)로 만들어 함수가 끝나자마자 사라지는 경우 → `self.mythread`로 보관합니다. 둘째, 스레드가 도는 채로 창을 닫는 경우 → `closeEvent`에서 `stop()`과 `wait()`를 부릅니다.

#### ❌ ④ 시그널을 \_\_init\_\_ 안에서 만든다

27장과 같은 실수입니다. `send_command = pyqtSignal(int)`는 `class` 줄 바로 아래에 클래스 변수로 만듭니다.

#### ❌ ⑤ 반복문에 쉬는 시간이 없다

`while self.running:` 안에 `msleep()`이나 기다리는 동작이 전혀 없으면 스레드가 쉬지 않고 돌아 CPU를 100% 가까이 씁니다. 시그널을 쉴 새 없이 보내면 메인 스레드도 그것을 처리하느라 느려집니다.

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - `msleep(100)`의 100을 50으로 바꾸면 LED는 몇 초 간격으로 깜빡이나요?
> - `emit(1)` 대신 보낸 횟수를 세어 `emit(횟수)`로 보내고, Main Window의 Label이나 LCD에 표시해 보세요. (이때 `if cmd == 1:`도 고쳐야 합니다.)
> - stop을 누르면 LED가 항상 흑색(OFF)이 되게 해 보세요.
> - 스레드의 `finished` 시그널을 슬롯에 연결해서, 스레드가 끝나면 터미널에 '스레드 종료'를 출력해 보세요.

> <b>📌 31장 핵심 정리</b>
>
> - 슬롯에서 오래 걸리는 일을 하면 event loop가 멈춰 화면이 멈춘다. 그런 일은 QThread로 옮긴다.
> - `class MyThread(QThread)`를 만들어 `run()`을 재구현하고, `start()`로 시작한다. `run()`이 끝나면 스레드도 끝난다.
> - 작업 스레드는 Widget을 건드리지 않고 시그널을 `emit()`한다. 화면은 Main Window의 슬롯이 바꾼다.
> - 멈출 때는 `running` 같은 변수를 False로 바꾸고, 창을 닫을 때는 `wait()`로 끝나기를 기다린다.

===================================================== CH 32

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 30장](ch30_subclassing.md) &nbsp;|&nbsp; [32장 →](ch32_camera.md)
