PyQt 입문 교재 예제 파일 (ex01 ~ ex53)
================================


- 준비: pip install PyQt5
- ex01 ~ ex07 : 파일 하나가 예제 하나입니다.  예) python ex01_hello.py
    * ex03 은 먼저 변환이 필요합니다 (교재 3.5절):
        python -m PyQt5.uic.pyuic -x gui.ui -o gui.py
- ex05b, ex08 ~ ex53 : 폴더 하나가 예제 하나입니다 (gui.ui + Main.py).
    그 폴더로 이동한 뒤  python Main.py  (교재 3.7절)
    * ex12_resource, ex13_label_bg 는 그 폴더에서 먼저 한 번 (교재 6.7절):
        pyrcc5 res.qrc -o res_rc.py
    * ex45 ~ ex47 은 화면 파일이 두 개입니다 (main_wnd.ui + dialog.ui, 교재 25.3절).
    * ex50, ex51 은 myButton.py, ex52 는 mythread.py, ex53 은 Thread.py 가 같은 폴더에 있어야 합니다.
    * ex53_camera 는 pip install opencv-python 과 카메라가 필요합니다 (교재 32장).
