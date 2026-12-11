import threading

def first():
    for i in range(1,6):
        print(f"First Task {i}")
def second():
    for i in range(1,6):
        print(f"Second Task {i}")
def third():
    for i in range(1,6):
        print(f"Third Task {i}")
t2=threading.Thread(target=second())
t1=threading.Thread(target=first())
t3=threading.Thread(target=third())


print("main program completed")

t2.start()
t2.join()
print("second task completed")
t1.start()
t1.join()
print("first task completed")
t3.start()
t3.join()
print("third task completed")

