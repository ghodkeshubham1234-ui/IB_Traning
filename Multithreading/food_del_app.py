import threading
import time 

def order_preparation(order):
    for i in range(2,11,2):
        print(f"{order} is preparing {i *10}% ")
        time.sleep(1)
    print("Order is ready")
def payment_processing():
    time .sleep(3)
    print("payment Successful")
def delivery_agent():
    print("Assianing a delivery partner..")
    time.sleep(4)
    print("Dilevery agent is assigned")


t1=threading.Thread(target=order_preparation("Pizza"))
t2=threading.Thread(target=payment_processing)
t3=threading.Thread(target=delivery_agent)

t1.start()
t2.start()
t3.start()
t3.join()
print("Order successfuly placed")