import threading
lock=threading.Lock()
counter =0
def demo():
    global counter
    for i in range(10):     
        lock.acquire()
        counter+=1
        lock.release()
        print(f"{threading.current_thread().name}  {counter}")
t1=threading.Thread(target=demo,name="Thread-1")
t2=threading.Thread(target=demo,name="Thread-2")

t1.start()
t2.start()

t1.join()
t2.join()