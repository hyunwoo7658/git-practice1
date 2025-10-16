import tkinter as tk

# 기본 창 생성
window = tk.Tk()

# 창 제목 설정
window.title("메모장")

# "메모장을 만들어봐요" 텍스트를 표시할 라벨(Label) 위젯 생성
label = tk.Label(window, text="메모장을 만들어봐요")
label.pack() # 라벨을 창에 배치

# 창이 화면에 계속 표시되도록 이벤트 루프 실행
window.mainloop()
