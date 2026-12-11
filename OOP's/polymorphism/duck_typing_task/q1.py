"""
payment system using duck typing create 3 classes UPI , cresit card ,cash, use pay method

"""
class upi:
    def pay(self):
        print("payment is paid by upi")
class credit_card:
    def pay(self):
        print("payment is paid by credit_card")
class cash:
    def pay(self):
        print("payment is paid by cash")

def make_payment(payment_method):
    payment_method.pay()
u=upi()
cc=credit_card()
c=cash()

make_payment(u)
make_payment(cc)
make_payment(c)