import time, asyncio

# 동기와 비동기

# 1. 동기 (Sync)    : 코드가 동기적으로 동작 (= 코드가 반드시 작성된 순서 그대로 실행)
def delivery(name, mealtime):
    print(f"{name}에게 배달 완료!")
    time.sleep(mealtime)
    print(f"{name} 식사 완료, {mealtime}시간 소요...")
    print(f"{name} 그릇 수거 완료")

def main():
    delivery("A", 1)
    delivery("B", 1)
    delivery("C", 1)

if __name__ == "__main__":
    start = time.time()
    print(main())  # None
    end = time.time()
    print(end - start)


# 2. 비동기 (Async) : 코드가 비동기적으로 동작 (= 코드가 반드시 순차적으로 실행되지 않음)
# 요청/응답을 주고 받는 환경에서는 비동기 코드가 더 유리
async def delivery(name, mealtime):
    print(f"{name}에게 배달 완료!")
    await asyncio.sleep(mealtime)
    print(f"{name} 식사 완료, {mealtime}시간 소요...")
    print(f"{name} 그릇 수거 완료")
    return mealtime


async def main():
    result = await asyncio.gather(
        # await 키워드를 사용해서 비동기 함수를 동기적으로 사용하도록 할 수 있음 (비동기 환경에서 순차 처리를 위해)
        # await delivery("A", 1),
        delivery("A", 1),
        delivery("B", 2),
        delivery("C", 3),
    )

    print(result)

if __name__ == "__main__":
    start = time.time()
    asyncio.run(main())
    end = time.time()
    print(end - start)
