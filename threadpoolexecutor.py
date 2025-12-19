from concurrent.futures import ThreadPoolExecutor
import threading
import requests
import time


urls = [
    "https://jsonplaceholder.typicode.com/comments",
    "https://jsonplaceholder.typicode.com/comments",
    "https://jsonplaceholder.typicode.com/comments",
    "https://jsonplaceholder.typicode.com/comments",
    "https://jsonplaceholder.typicode.com/comments",
    "https://jsonplaceholder.typicode.com/comments"
]


def make_request(args) -> None:
    url, number = args
    print(f"{number} requests is executed on thread {threading.current_thread().name}")
    print(f"{number} request started")
    requests.get(url)
    print(f"{number} request finished")
    return


def main():
    # threads = []
    # for ind, url in enumerate(urls, start=1):
    #     thread = threading.Thread(
    #         target=make_request, args=(url, ind), daemon=True
    #     )
    #     threads.append(thread)
    # for thread in threads:
    #     thread.start()
    # for thread in threads:
    #     thread.join()
    # print("main thread is finished")
    with ThreadPoolExecutor(max_workers=6) as executor:
        executor.map(make_request, zip(urls, range(1, 7)))


start_time = time.time()
main()
print(time.time() - start_time)
