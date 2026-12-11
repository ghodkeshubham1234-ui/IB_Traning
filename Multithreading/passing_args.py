import threading
import time
# def fun1(args):
#         for i in range(args,0,-1):
          
#             time.sleep(1)
#             print(i)

def calculate(name,mark):
    #for i in range(4):
        print("name is : ",name)
        total=sum(mark)
        per=(total/ 500)*100
        print(f"Total mark {total}")
        print(f"Percentage is {per}")
        


t1=threading.Thread(target=calculate,args=("Shubham",(75,80,95,90,85)))
t2=threading.Thread(target=calculate,args=("Anmol",(75,80,95,70,65)))
t3=threading.Thread(target=calculate,args=("om",(90,80,95,90,85)))

t1.start()
t1.join()
t2.start()
t2.join()
t3.start()
print("These are result  of all students ")
