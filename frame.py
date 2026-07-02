# 포모도로 타이머
# 1포모도로 = 25분간의 집중시간 + 5분간의 휴식
# 4포모도로 = 1사이클
# 1사이클 마다 15분 이상(보통 30분)의 대휴식을 가짐
'''의사코드
1포모도로
    25분 집중
    5분 휴식
2포모도로
    25분 집중
    5분 휴식
3포모도로
    25분 집중
    5분 휴식
4포모도로
    25분 집중
    5분 휴식
대휴식
    30분 휴식
'''
# 대충 이런 느낌
# 커스텀 기능은 일단 나중에 집어넣는 걸로 하고
import time
import tkinter as tk

def pomodoro():
    time.sleep(25*60)
    time.sleep(5*60)
    
def long_break():
    time.sleep(30*60)
    
root = tk.TK()

print('1 pomodoro')
pomodoro()
print('2 pomodoro')
pomodoro()
print('3 pomodoro')
pomodoro()
print('4 pomodoro')
pomodoro()
long_break()