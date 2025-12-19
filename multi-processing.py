import multiprocessing
import time


def fib(n: int) -> int:
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


def main():
    processes = []
    results = multiprocessing.Queue()
    
    def wrapper(x, q):
        q.put(fib(x))
    
    for i in range(5):
        process = multiprocessing.Process(target=wrapper, args=(38, results))
        processes.append(process)
        process.start()
    for process in processes:
        process.join()
        
    output = []
    while not results.empty():
        output.append(results.get())
    print(output)


start = time.time()
main()
print("Time:", time.time() - start)
