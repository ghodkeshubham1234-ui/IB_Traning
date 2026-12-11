class product:
    def __init__(self,product_name,price):
        self.product_name=product_name
        self.price=price
class order(product):
    def __init__(self, product_name, price,quantity):
        self.quantity=quantity
        super().__init__(product_name, price)

    def calculate(self):
        total_amount=0
        self.total_amount=self.quantity * self.price
class delivery(order):
    def __init__(self, product_name, price, quantity,address,charges):
        self.address=address
        self.charges=charges
        super().__init__(product_name, price, quantity)
    def del_detail(self):
        super().calculate()
        print(f" Product Name : {product_name} \n Price : {price} \n Quantity : {quantity} \n Delivery Adderss : {address} \n charges : {self.charges} Total Amount : {self.total_amount+ self.charges}")
product_name=input("Enter product name")
price=int(input("Enter prize :"))
quantity=int(input("Enter quantity :"))
address=input("Enter your address :")
charges=99
d1=delivery(product_name,price,quantity,address,charges)
d1.calculate()
d1.del_detail()