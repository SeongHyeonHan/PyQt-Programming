[📚 목차](../README.md) &nbsp;|&nbsp; [← 31장](ch31_qthread.md) &nbsp;|&nbsp; [33장 →](ch33_counter-project.md)

# 32장 카메라 — 스레드로 영상을 화면에 표시하기

> <b>🎯 이 장에서 배우는 것</b>
>
> - OpenCV로 카메라에서 영상을 한 장씩 읽어 오는 방법
> - 카메라를 읽는 일을 스레드에 맡기고, 읽은 영상을 시그널로 전달하는 구조
> - OpenCV의 영상(NumPy 배열)을 QImage → QPixmap으로 바꿔 QLabel에 표시하는 방법

## 32.1 ① 역할과 준비

"[예제 1] 스레드를 활용한 카메라 구현 코드를 분석하라." 카메라 영상은 사진을 1초에 수십 장씩 계속 읽어 와야 보입니다. 31장에서 본 '계속 되풀이되는 일'이므로 스레드가 맡습니다. 31장의 LED 예제에서 시그널이 정수 대신 <b>영상 한 장</b>을 실어 나르는 것으로 바뀐다고 생각하면 됩니다.

카메라를 다루는 방법으로는 PyQt5의 Qt Multimedia도 있지만, <b>OpenCV</b>를 사용하면 그 방식에 비해 구현이 쉽습니다. 터미널에서 설치합니다.

<b>터미널에 입력</b>

```bash
pip install opencv-python
```

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>OpenCV</b> — 영상 처리에 널리 쓰이는 라이브러리. Python에서는 `import cv2`로 씁니다. 설치할 때의 이름(opencv-python)과 import할 때의 이름(cv2)이 다릅니다.
>
> <b>프레임(frame)</b> — 동영상을 이루는 사진 한 장. 프레임을 빠르게 바꿔 보여 주면 움직이는 영상으로 보입니다.
>
> <b>NumPy 배열</b> — 숫자를 표처럼 모아 놓은 자료. OpenCV는 영상 한 장을 '세로 × 가로 × 색 3개'짜리 NumPy 배열로 돌려줍니다. opencv-python을 설치하면 NumPy도 함께 설치됩니다.
>
> <b>BGR / RGB</b> — 한 점의 색을 저장하는 순서. OpenCV는 파랑·초록·빨강(BGR) 순서로, Qt는 빨강·초록·파랑(RGB) 순서로 다룹니다.

<p align="center">
<img src="../images/fig09.png" width="810" alt="카메라 스레드가 프레임 1개를 시그널로 보내 주면 Main Window가 화면에 그린다.">
<br><sub>카메라 스레드가 프레임 1개를 시그널로 보내 주면 Main Window가 화면에 그린다.</sub>
</p>

## 32.2 ② 주요 함수

| 함수 | 내용 |
|---|---|
| <b>QCameraInfo.availableCameras()</b> | 시스템(PC)에 사용 가능한 카메라 장치 목록을 불러온다. 각 항목의 `description()`이 장치 이름이다 (`PyQt5.QtMultimedia`) |
| <b>cv2.VideoCapture(번호, cv2.CAP_DSHOW)</b> | 선택한 카메라 장치와 연결하여 영상 캡처 객체를 생성한다. 번호는 0부터 |
| <b>cap.isOpened()</b> | 카메라가 정상적으로 열려 있는지 확인한다 |
| <b>cap.read()</b> | 카메라에서 한 프레임의 영상을 읽어 <b>(성공 여부, 이미지 데이터)</b>를 반환한다 |
| <b>cap.release()</b> | 사용이 끝난 카메라 자원을 해제한다 |
| <b>cv2.cvtColor(영상, cv2.COLOR_BGR2RGB)</b> | 색 순서를 BGR에서 RGB로 바꾼 새 영상을 돌려준다 |
| <b>QImage(data, w, h, 한 줄 바이트 수, 형식)</b> | 메모리에 있는 영상 데이터로 QImage 객체를 만든다 (`PyQt5.QtGui`) |
| <b>image.copy()</b> | 영상 데이터를 따로 복사해 가진 새 QImage를 돌려준다 |
| <b>image.scaled(w, h, Qt.KeepAspectRatio)</b> | 비율을 유지하면서 w × h 안에 들어가도록 크기를 바꾼 QImage를 돌려준다 |
| <b>QPixmap.fromImage(image)</b> | QImage를 화면 표시용인 QPixmap으로 바꾼다 |

> [!NOTE]
> <b>용어 풀이</b>
>
> <b>QImage와 QPixmap</b> — 둘 다 그림을 담는 객체입니다. QImage는 점 하나하나를 읽고 고치거나 스레드 사이에 주고받기에 알맞고, QPixmap(6장)은 화면에 그리기에 알맞습니다. 그래서 스레드는 QImage를 보내고, Main Window가 QPixmap으로 바꿔 Label에 넣습니다.

## 32.3 ③ 코드 예제 — 화면과 Main.py

### 1. 화면 디자인

`lblImg` → 카메라 영상을 출력 → 640 × 480 크기. Label의 minimumSize를 640 × 480으로 정해 둡니다.

🖼️ <b>화면 구성 — ex53_camera / gui.ui</b> (Designer에서 만드는 화면 — Main Window)

창 크기 660 × 500 · windowTitle: <b>MainWindow</b>

| objectName | 종류 | Designer에서 정할 값 |
|---|---|---|
| verticalLayout | 수직 Layout |   |
| └&nbsp;lblImg | QLabel | minimumSize: 640 × 480 · alignment: AlignCenter |

```text
ex53_camera/
 ├─ Main.py        ← Main Window (스레드 생성, 영상 표시)
 ├─ Thread.py      ← 카메라를 읽는 CameraThread 클래스
 └─ gui.ui
```

### 2. Main.py

📄 <b>[ex53_camera / Main.py](../examples/ex53_camera/Main.py)</b>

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
from Thread import CameraThread


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        # 스레드 생성 및 시그널 connect 연결
        self.camera_thread = CameraThread(self)
        self.camera_thread.send_image.connect(self.handle_data)
        # 카메라 스레드 스타트
        self.camera_thread.start()

    def handle_data(self, image):
        # 스레드가 전달해준 이미지이므로 Pixmap 전환 출력
        pixmap = QPixmap.fromImage(image)
        self.lblImg.setPixmap(pixmap)

    def closeEvent(self, event):
        # 창을 닫기 전에 카메라 스레드를 멈추고 끝날 때까지 기다린다
        self.camera_thread.stop()
        self.camera_thread.wait()
        event.accept()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

| 줄 | 설명 |
|---|---|
| 2 | QImage를 화면용으로 바꿀 `QPixmap`을 import한다. |
| 13 | `Thread.py`에서 `CameraThread` class를 가져온다. |
| 21\~22 | 카메라 스레드 생성 후 시그널/슬롯을 설정한다. `send_image` 시그널을 `handle_data`에 연결한다. |
| 24 | 스레드를 시작한다. 프로그램이 뜨자마자 카메라가 켜진다. |
| 26\~29 | 카메라 스레드가 프레임 1개를 시그널로 보내 주면 화면에 그린다. 스레드가 전달해 준 것은 QImage이므로 `QPixmap.fromImage()`로 전환해서 `setPixmap()`으로 출력한다(6장). |
| 31\~35 | 창을 닫을 때 스레드를 멈추고 끝나기를 기다린다. 이렇게 해야 카메라가 해제(release)되고 프로그램이 깨끗하게 끝난다. |

## 32.4 ③ 코드 예제 — Thread.py

📄 <b>[ex53_camera / Thread.py](../examples/ex53_camera/Thread.py)</b>

```python
import cv2
from PyQt5.QtCore import QThread, pyqtSignal, Qt
from PyQt5.QtGui import QImage
from PyQt5.QtMultimedia import QCameraInfo


class CameraThread(QThread):
    send_image = pyqtSignal(QImage)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.running = False
        self.cap = None

    def run(self):
        target = self.init_capture()
        if target < 0: return
        self.cap = cv2.VideoCapture(target, cv2.CAP_DSHOW)
        if not self.cap.isOpened(): return
        self.running = True
        while self.running:
            if not self.process_video_frame(): break
        if self.cap and self.cap.isOpened():
            self.cap.release()
        self.running = False

    def init_capture(self):
        cameras = QCameraInfo.availableCameras()
        if not cameras:
            print("연결된 카메라 장치가 없습니다!")
            return -1

        for i, camera in enumerate(cameras):
            print(f"{i}번 카메라: {camera.description()}")

        target_index = 0
        if len(cameras) > target_index:
            print(f"현재 선택된 카메라: {cameras[target_index].description()}")
            return target_index
        else:
            print("지정한 카메라 인덱스를 찾을 수 없어 기본 0번을 사용합니다.")
            return 0

    def process_video_frame(self):
        ret, cv_img = self.cap.read()
        if not ret:
            print("프레임을 읽지 못했습니다.")
            return False

        # BGR -> RGB 변환
        rgb_image = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
        # 이미지 크기 및 채널 정보
        h, w, ch = rgb_image.shape
        # 한 줄의 바이트 수 계산
        bytes_per_line = ch * w
        # NumPy 배열을 QImage로 변환
        convert_to_qt_format = QImage(
            rgb_image.data, w, h, bytes_per_line, QImage.Format_RGB888).copy()
        # 640x480 크기에 맞게 비율을 유지하며 스케일링
        p = convert_to_qt_format.scaled(640, 480, Qt.KeepAspectRatio)
        # 변환된 이미지 전달
        self.send_image.emit(p)
        return True

    def stop(self):
        self.running = False
```

## 32.5 ④ 코드 해설

### \_\_init\_\_과 run()

| 줄 | 설명 |
|---|---|
| 1\~4 | OpenCV(`cv2`), 스레드와 시그널, QImage, 카메라 목록을 얻는 `QCameraInfo`를 import한다. |
| 8 | QImage 하나를 전달하는 시그널. 클래스 변수로 만든다. |
| 10\~13 | 변수 초기화. `self.running`: Thread 동작 파악용 변수, `self.cap`: 카메라 객체(아직 없으므로 None). |
| 16\~17 | `init_capture()`가 사용할 카메라 장치를 선택하고 인덱스를 반환한다. 0보다 작으면(카메라 없음) `run()`을 끝낸다 → 스레드도 끝난다. |
| 18 | 선택한 카메라와 연결한다. `cv2.CAP_DSHOW`는 Windows의 DirectShow 방식으로 열라는 뜻이다. |
| 19 | 카메라가 열리지 않았으면 끝낸다. |
| 20\~22 | `running`이 True인 동안 `process_video_frame()`을 되풀이한다. 프레임을 읽지 못해 False가 돌아오면 `break`로 반복을 끝낸다. |
| 23\~24 | 반복이 끝나면 카메라 자원을 해제한다. |
| 25 | 카메라 오류로 반복이 끝난 경우에도 `running`이 False가 되게 한다. |

31장과 달리 반복문에 `msleep()`이 없습니다. `cap.read()`가 다음 프레임이 준비될 때까지 기다려 주기 때문에, 반복은 카메라의 속도(보통 1초에 30장 안팎)에 맞춰 돕니다.

### init_capture()

| 줄 | 설명 |
|---|---|
| 28 | 시스템(PC)에 사용 가능한 카메라 장치 목록을 불러온다. |
| 29\~31 | 목록이 비어 있으면 메시지를 출력하고 -1을 리턴한다. |
| 33\~34 | 찾은 카메라의 번호와 이름을 모두 출력한다. `enumerate()`는 목록의 항목을 0부터 번호와 함께 꺼내 준다. |
| 36 | 사용할 카메라의 번호. 카메라가 여러 대일 때 다른 것을 쓰려면 이 숫자를 바꾼다. |
| 37\~39 | 그 번호의 카메라가 있으면 이름을 출력하고 번호를 리턴한다. 리턴한 값은 `run()`의 `cv2.VideoCapture()`에서 사용된다. |
| 40\~42 | 지정한 번호가 목록에 없으면 0번을 쓴다. |

### process_video_frame()

| 줄 | 설명 |
|---|---|
| 45 | `cap.read()`는 값 두 개를 돌려준다. `ret`는 성공 여부(True/False), `cv_img`는 이미지 데이터(NumPy 배열)이다. |
| 46\~48 | 읽지 못했으면 False를 리턴해 반복을 끝내게 한다. |
| 51 | BGR → RGB 변환. 이 줄이 없으면 빨강과 파랑이 서로 바뀐 영상이 나온다. |
| 53 | 이미지 크기 및 채널 정보. `shape`는 (세로, 가로, 채널 수)이다. 640 × 480 컬러 영상이면 `h=480, w=640, ch=3`. |
| 55 | 한 줄의 바이트 수 계산. 점 하나가 3바이트(R, G, B)이므로 한 줄은 `3 × w`바이트이다. 행 단위의 메모리 간격을 계산해서 QImage에 전달하는 것이다. |
| 57\~58 | NumPy 배열을 QImage로 변환한다. QImage는 NumPy 배열의 메모리를 <b>빌려서</b> 객체를 만든다. 함수가 끝나면 NumPy 배열은 사라지므로, 이를 방지하기 위해 `.copy()`로 데이터를 복사해 둔다. |
| 60 | 640 × 480 크기에 맞게 비율을 유지하며 스케일링한다. |
| 62 | 가공이 완료된 최종 이미지를 시그널로 전송한다. |
| 63 | 성공했으므로 True를 리턴한다. |
| 65\~66 | `stop()`. `running`을 False로 바꿔 `run()`의 반복을 끝낸다. |

## 32.6 ⑤ 실행 결과

<p align="center">
<img src="../images/ex53_camera_b.png" width="660" alt="카메라 영상이 640 × 480 크기로 표시된다. 이 그림은 실제 카메라 대신 시험용 영상을 넣어 실행한 화면이다. 왼쪽 위의 네모는 시험용 영상에서 파란색으로 그린 것으로, 실제 화면에서 파랗게 보이면 BGR → RGB 변환이 맞게 된 것이다(흑백 인쇄에서는 검게 보인다).">
<br><sub>카메라 영상이 640 × 480 크기로 표시된다. 이 그림은 실제 카메라 대신 시험용 영상을 넣어 실행한 화면이다. 왼쪽 위의 네모는 시험용 영상에서 파란색으로 그린 것으로, 실제 화면에서 파랗게 보이면 BGR → RGB 변환이 맞게 된 것이다(흑백 인쇄에서는 검게 보인다).</sub>
</p>

<b>실행 결과 (터미널 출력)</b>

```text
0번 카메라: USB2.0 HD UVC WebCam
현재 선택된 카메라: USB2.0 HD UVC WebCam
# 창 닫기 → 스레드 종료 : True
```

실행하면 터미널에 찾은 카메라의 이름이 출력되고(이름은 컴퓨터마다 다릅니다), 창에 카메라 영상이 나타납니다. 창을 닫으면 스레드가 끝나고 카메라의 표시등이 꺼집니다. 카메라가 없는 컴퓨터에서는 `연결된 카메라 장치가 없습니다!`가 출력되고 빈 창만 뜹니다.

이 교재를 만든 환경에는 카메라가 없어서, 카메라 부분만 시험용 영상으로 바꿔 넣고 나머지 코드(색 변환, QImage 변환, 크기 조절, 시그널 전달, 종료)를 실행해 확인했습니다. 실제 카메라와 `cv2.CAP_DSHOW`로 여는 부분은 Windows PC에서 직접 확인해 보세요.

## 32.7 ⑥ 자주 하는 실수

#### ❌ ① No module named 'cv2'

OpenCV가 설치되지 않았습니다. `pip install opencv-python`으로 설치합니다. `pip install cv2`가 아닙니다.

#### ❌ ② 사람 얼굴이 파랗게 나온다

BGR → RGB 변환(`cv2.cvtColor`)을 빼먹었거나, 변환한 `rgb_image`가 아니라 원래의 `cv_img`로 QImage를 만들었습니다.

#### ❌ ③ 영상이 깨지거나 프로그램이 갑자기 꺼진다

QImage를 만들 때 `.copy()`를 빼먹으면, 이미 사라진 NumPy 배열의 메모리를 화면에 그리려다 문제가 생깁니다.

#### ❌ ④ 화면이 검게 나오거나 카메라가 열리지 않는다

다른 프로그램(화상 회의 프로그램, 카메라 앱, 먼저 실행해 둔 내 프로그램)이 카메라를 쓰고 있으면 열리지 않습니다. 그 프로그램을 끄고 다시 실행합니다. 카메라가 여러 대이면 `target_index`를 1로 바꿔 봅니다.

#### ❌ ⑤ Windows가 아닌 컴퓨터에서 카메라가 열리지 않는다

`cv2.CAP_DSHOW`는 Windows 전용입니다. macOS나 Linux에서는 `cv2.VideoCapture(target)`처럼 두 번째 인자를 빼고 씁니다.

#### ❌ ⑥ 창을 닫았는데 카메라 표시등이 꺼지지 않거나 오류가 난다

`closeEvent`에서 `stop()`과 `wait()`를 부르지 않았습니다(31.7절 ③).

> [!IMPORTANT]
> <b>직접 해 보기</b>
>
> - 51번째 줄 앞에 `cv_img = cv2.flip(cv_img, 1)`을 넣어 거울처럼 좌우가 뒤집힌 영상으로 만들어 보세요.
> - 화면에 start, stop 버튼을 놓고 31장처럼 버튼으로 카메라를 켜고 끄게 해 보세요.
> - '캡처' 버튼을 만들어, 누르면 `self.lblImg.pixmap().save('capture.png')`로 지금 화면을 파일로 저장해 보세요.
> - 60번째 줄의 640, 480을 320, 240으로 바꾸면 어떻게 되나요?

> <b>📌 32장 핵심 정리</b>
>
> - 카메라는 스레드에서 읽는다: `cv2.VideoCapture()`로 열고, 반복해서 `cap.read()`, 끝나면 `cap.release()`.
> - 변환 순서: BGR 배열 → `cvtColor`로 RGB → `QImage(…).copy()` → `scaled()` → 시그널 → `QPixmap.fromImage()` → `setPixmap()`.
> - 창을 닫을 때는 스레드를 멈추고 `wait()`로 기다린다.

---

[📚 목차](../README.md) &nbsp;|&nbsp; [← 31장](ch31_qthread.md) &nbsp;|&nbsp; [33장 →](ch33_counter-project.md)
