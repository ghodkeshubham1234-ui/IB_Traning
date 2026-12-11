class parent :
    def show(self):
        print("Its a parent class method")
class child(parent):
    def show1(self):
        print("Its a child class method")
c1=child()
c1.show()
c1.show1()