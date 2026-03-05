# 컴퓨터 구조와 OS 기본

'''
1. 컴퓨터 구성 요소
1) CPU (중앙처리장치) : 프로그램의 명령어를 해석하고 실행하는 장치 (컴퓨터의 연산과 제어를 담당하는 핵심 구성 요소)
2) 메모리
  - 주 메모리   : 작업에 필요한 프로그램과 데이터를 저장하는 장소 (CPU가 직접 접근하여 사용하는 메모리)
  - 보조 메모리 : 데이터를 일시적 또는 영구적으로 저장하는 장소 (CPU가 직접 접근하지 않고, I/O를 통해 접근)
3) 입출력 장치  : 키보드, 마우스, 모니터, 프린터 등
4) 시스템 버스  : 각각의 구성 요소들을 연결하고 데이터를 주고 받기 위한 통신 경로


2. 운영체제 (OS) : 컴퓨터 시스템을 운영하고 관리하는 시스템 소프트웨어 (WindowOS, MacOS, Ubuntu ...)
- 운영체제가 없는 컴퓨터는 처음에 설계한 상태로만 사용할 수 있는 단순 계산기에 불과 
- 운영체제가 있는 컴퓨터를 프로그램이 가능한 기계라고 함

3. 프로그램과 프로세스
- 프로그램 (Program) : 저장장치에 저장된 실행 파일로, 아직 실행되지 않은 정적인 상태
- 프로세스 (Process) : 운영체제가 관리하는 작업 단위로 실행중인 동적인 상태
    > 프로세스가 생성되면 CPU는 프로세스가 해야할 작업 수행 (CPU가 처리하는 작업의 단위가 스레드)

4. 스레드 : 프로세스 내에서 실행되는 여러 작업의 단위 (싱글스레드 / 멀티스레드)
'''

# 동시성(병행성) vs 병렬성

'''
1. 동시성(Concurrency)
: 여러 작업을 동시에 처리하는 것처럼 보이도록 관리하는 개념
  - Context Switching을 통해 작업을 교체하면서 진행 (한 순간에 하나의 작업만 실행)
  - 싱글 스레드 / 멀티 스레드 환경 모두 구현 가능
  - 논리적(추상적) 개념

- 실행결과
  Task1 실행 0
  Task2 실행 0
  Task1 실행 1
  Task2 실행 1
'''

import asyncio

async def task(name):
    for i in range(3):
        print(f"{name} 실행 {i}")
        await asyncio.sleep(1)

async def main():
    await asyncio.gather(
        task("Task1"),
        task("Task2")
    )

asyncio.run(main())



'''
2. 병렬성(Parallelism)
: 여러 작업이 실제로 동시에 실행되는 것
  - 한 번에 여러 작업을 병렬적으러 처리
  - 멀티코어 환경에서 사용 가능
  - 물리적 개념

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