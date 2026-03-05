# 멀티프로세싱

'''
멀티프로세싱 (Multi Processing)
: 하나의 프로그램에서 여러 개의 프로세스를 생성하여 작업을 동시에 수행하는 방식

- 각 프로세스는 독립적인 메모리 공간을 가짐
- 여러 CPU 코어를 활용하여 실제 병렬 처리가 가능
- 안정성이 높지만 프로세스 생성 비용이 큼

- 구조
  CPU Core1 → Process1
  CPU Core2 → Process2
'''
from multiprocessing import Process
import time

def task(name):
    for i in range(3):
        print(f"{name} 실행 {i}")
        time.sleep(1)

p1 = Process(target=task, args=("Process1",))
p2 = Process(target=task, args=("Process2",))

p1.start()
p2.start()

p1.join()
p2.join()

'''
- 실행 결과
    Process1 실행 0
    Process2 실행 0
    Process1 실행 1
    Process2 실행 1
    Process1 실행 2
    Process2 실행 2
'''

# 멀티프로세싱 특징
# 1) 메모리 독립성 : 각 프로세스는 독립된 메모리 공간을 사용 -> 다른 프로세스의 데이터에 직접 접근 불가 (데이터 공유가 어려움)
# 2) 높은 안정성 : 하나의 프로세스가 오류로 종료되더라도 다른 프로세스에는 영향을 주지 않음

# 데이터 공유가 어려운 점을 해결하기 위해 Queue를 사용
# Queue를 사용하면 프로세스 간 데이터를 전달할 수 있음
from multiprocessing import Process, Queue

def task(q):
    q.put("작업 완료")

q = Queue()

p = Process(target=task, args=(q,))
p.start()
p.join()

print(q.get())