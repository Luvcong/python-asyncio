import aiohttp
import time
import asyncio

# 루틴     : 프로그램 실행 흐름 단위
# 메인루틴 : 프로그램 전체 실행 흐름
# 서브루틴 : 하나의 작업을 수행하는 함수 (단일 진입/종료)
# 코루틴   : 실행을 중단하고 다시 이어서 실행할 수 있는 루틴 (상태 유지) 

'''
[루틴 / 메인루틴 / 서브루틴 / 코루틴]

- 1. 루틴 (Routine)
: 프로그램에서 일련의 명령어들이 순차적으로 실행되는 코드 흐름을 의미
: 하나의 작업을 수행하기 위해 정의된 '논리적인 실행 단위'

- 2. 메인루틴 (Main Routine)
: 프로그램에서 실행 시 가장 먼저 시작되는 기본 실행 흐름 (전체 프로그램의 제어 흐름을 담당하는 중심 루틴)
    > 프로그램의 시작 지점(entry point)
    > 전체 흐름 제어
    > 다른 루틴을 호출하여 작업 위임
: 서브루틴(함수, 메서드)을 호출하여 작업을 분리하고 실행

- 메인루틴과 서브루틴의 예시
    메인루틴
    ├─ 로그인 처리 (서브루틴)
    ├─ 데이터 조회 (서브루틴)
    └─ 결과 출력 (서브루틴)

- 3. 서브루틴 (Subroutine)
: 특정 작업을 수행하기 위해 분리된 코드 블록
    > 하나의 진입점(entry point)과 하나의 종료점(exit point)
    > 실행 중에는 호출한 쪽으로 제어권이 돌아가지 않음
: 일반적으로 함수(Function)나 메서드(Method)를 의미
: 메인루틴 또는 다른 서브루틴에서 호출되어 실행

- 서브루틴 동작 순서 (호출 -> 실행 -> 종료(return) -> 복귀)
: 프로그램 실행 시 서브루틴은 정의된 상태로 존재
-> 호출되면 현재 실행 흐름을 잠시 멈추고 해당 서브루틴으로 이동
-> 서브루틴 실행
-> return을 통해 호출된 지점(메인루틴)으로 다시 복귀

- 4. 코루틴 (Coroutine)
: 서브루틴을 확장한 개념
: 실행 도중 일시 중단(suspend)했다가 중단된 지점부터 다시 실행(resume)할 수 있는 루틴
    > 실행 도중 현재 상태를 유지한 채로 호출자에게 제어권 반환 가능 (yield / await)
    > 중단 시점의 상태 보존 (지역변수, 실행위치, 스텍상태 등..)
    > 여러 진입점/종료점 존재

- 코루틴 동작 순서 (호출 -> 실행 -> 중단 -> 다른 작업 -> 재개 -> 중단 -> 재개 -> 종료)
'''

# 코루틴
async def hello_world() :
    return print('hello world!')
    
if __name__ == '__main__' :
    asyncio.run(hello_world())


# 웹 스크리핑 코루틴 예시
async def fetcher(session, url):
    async with session.get(url) as response:
        return await response.text()

async def main():
    urls = ["https://naver.com", "https://google.com", "https://instagram.com"] * 10

    async with aiohttp.ClientSession() as session:
        result = await asyncio.gather(*[fetcher(session, url) for url in urls])
        print(result)

if __name__ == "__main__":
    start = time.time()
    asyncio.run(main())
    end = time.time()
    print(end - start)  # 4.8
