import requests

# 바운드와 블로킹

# 1. 바운드
# 1) CPU 바운드 : 프로그램이 실행될 때 실행 속도가 CPU 속도에 의해 제한됨을 의미
#   └ 복잡한 수학 수식을 계산하는 경우 컴퓨터의 실행속도가 느려짐
def cpu_bound_func(number: int):
    total = 1
    arrange = range(1, number + 1)
    for i in arrange:
        for j in arrange:
            for k in arrange:
                total *= i * j * k

    return total


if __name__ == "__main__":
    result = cpu_bound_func(50)
    print(result)

# 2) I/O 바운드 : 프로그림이 실행될 때 I/O에 의해 제한됨을 의미
# 사용자가 입력을 하고, 입력 값에 대한 결과 값을 출력해주는 프로그래밍
def io_bound_func():
    print("값을 입력해주세요.")
    input_value = input()
    return int(input_value) + 100

if __name__ == "__main__":
    result = io_bound_func()
    print(result)

# 컴퓨터와 컴퓨티끼리 통신을 할 때에도 I/O 바운드 발생 (= Network I/O)
def io_bound_func():
    result = requests.get("https://google.com")
    return result

if __name__ == "__main__":
    result = io_bound_func()
    print(result)

# 2. 블로킹 : 바운드에 의해 코드가 멈추게 되어 다음 코드로 진행하지 못하는 상태

# 3. 논블로킹 : 블로킹과의 반대 개념