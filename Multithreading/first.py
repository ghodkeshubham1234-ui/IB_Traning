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
t1=threading.Thread(target=first())
t2=threading.Thread(target=second())
t3=threading.Thread(target=third())



t2.start()
t1.start()
t3.start()
