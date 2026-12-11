import threading
import time

def download():
    for i in range(1,5):
        print(f"Downloading file {i}")
        print("Child thread 1",threading.current_thread().name)

        time.sleep(1)
def process():
    for i in range(1,5):
        print(f"processing file {i}")
        print("Child thread 1",threading.current_thread().name)
        time.sleep(1)

t1=threading.Thread(target=download)
t2=threading.Thread(target=process)

t1.start()
time.sleep(1)

t2.start()
print("Main thread ",threading.current_thread().name)
