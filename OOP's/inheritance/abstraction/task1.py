from abc import ABC, abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self,amount):
        print("payment request received")
        print("Amount:",amount)
class upi(payment):
    def pay(self, amount):
        super().pay(amount)
        print("processing upi payment")
class credit_card(payment):
    def pay(self,amount):
        super().pay(amount)
        print("processing credit card payment")
u=upi()
u.pay(5000)
cd=credit_card()
cd.pay(6000)
