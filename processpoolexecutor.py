from concurrent.futures import ProcessPoolExecutor
import time


def fib(n: int) -> int:
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


def main():
    
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(fib, [38, 38, 38, 38]))
    print(results)


start = time.time()
main()
print("Time:", time.time() - start)

