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


def make_request(url: str, number: int) -> None:
    print(f"{number} requests is executed on thread {threading.current_thread().name}")
    print(f"{number} request started")
    requests.get(url)
    print(f"{number} request finished")
    return


def main():
    threads = []
    for ind, url in enumerate(urls, start=1):
        thread = threading.Thread(
            target=make_request, args=(url, ind), daemon=True
        )
        threads.append(thread)
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("main thread is finished")


start_time = time.time()
main()
print(time.time() - start_time)
