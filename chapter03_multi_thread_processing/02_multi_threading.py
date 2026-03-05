# 멀티스레딩

'''
멀티스레딩 (Multithreading) : 하나의 프로세스 내에서 여러 스레드가 동시에 작업을 수행하는 방식

- 하나의 프로세스 안에서 여러 작업을 동시에 처리 가능
- 스레드는 프로세스의 메모리를 공유
- 웹 서버, 게임, GUI 프로그램 등에서 많이 사용

- 구조
  Process
   ├─ Thread1
   ├─ Thread2
   └─ Thread3
'''

import threading
import time

def task(name):
    for i in range(3):
        print(f"{name} 실행 {i}")
        time.sleep(1)

t1 = threading.Thread(target=task, args=("Thread1",))
t2 = threading.Thread(target=task, args=("Thread2",))

t1.start()
t2.start()

t1.join()
t2.join()

'''
- 실행 결과
    Thread1 실행 0
    Thread2 실행 0
    Thread1 실행 1
    Thread2 실행 1
    Thread1 실행 2
    Thread2 실행 2
'''


# Race Condition : 여러 스레드가 동시에 공유 자원에 접근하여 예상하지 못한 결과가 발생하는 문제
import threading

count = 0

def increment():
    global count
    for _ in range(100000):
        count += 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print(count)

'''
- 기대 결과
    200000

- 실제 결과
    예측 불가능한 값
'''

# 위 문제(race condition)를 해결하기 위해 Lock을 사용
# Lock : 한 번에 하나의 스레드만 공유 자원에 접근하도록 제한하는 방법
count = 0
lock = threading.Lock()

def increment():
    global count
    for _ in range(100000):
        with lock:
            count += 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print(count)
'''
- 실행 결과
    200000
'''