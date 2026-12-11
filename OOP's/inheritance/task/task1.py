class customer :
    def __init__(self,name,mob_no):
        self.name=name
        self.mob_no=mob_no
    def display_customer(self):
        print(f"Name :{self.name}")
        print(f"Mobile Number :{self.mob_no}")

class FoodOrder(customer):
    def __init__(self,foodname,quantity,price):
        customer.__init__(self,name,mob_no)
        self.foodname=foodname
        self.quantity=quantity
        self.price=price
    def cal_tot(self):
        total=self.quantity * self.price
        print(f"Food Name :{self.foodname} \n Quantity :{self.quantity} Price : {self.price} Total = {total}")
name=input("Enter your Name :")
mob_no=int(input(" Enter your contact Number"))
#cus=customer(name,mob_no)
f1=FoodOrder("pizza",5,100)
#cus.display_customer()
f1.cal_tot()
