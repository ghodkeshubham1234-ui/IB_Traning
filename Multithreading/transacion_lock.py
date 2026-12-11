import threading
import time

# with lock 
balance =10000
lock=threading.Lock()
def withdrawal(amount):
    global balance
    with lock:
        new_balance=balance
        print("Total Amount",new_balance)
    
        new_balance=new_balance-amount
        balance=new_balance
   
        print(f"  Withdraw amount is {amount} Available Balance is {balance} {threading.current_thread().name}")
    #time.sleep(1)
t1=threading.Thread(target=withdrawal,args=(2000,),name="Thread1")
t2=threading.Thread(target=withdrawal,args=(3000,),name="Thread2")

t1.start()
t2.start()
t2.join()

print(f"total balance ={balance} {threading.current_thread().name}")
print("Transaction success")


#without lock
# import threading
# import time

balance =20000
def withdrawal(amount):
    global balance
    new_balance=balance
    print("Total Amount",new_balance)
    
    new_balance=new_balance-amount
    balance=new_balance
   
    print(f"  Withdraw amount is {amount} Available Balance is {balance} {threading.current_thread().name}")
    #time.sleep(1)
t1=threading.Thread(target=withdrawal,args=(2000,),name="Thread1")
t2=threading.Thread(target=withdrawal,args=(3000,),name="Thread2")

t1.start()
t2.start()
t1.join()
t2.join()

print(f"total balance ={balance} {threading.current_thread().name}")
print("Transaction success")