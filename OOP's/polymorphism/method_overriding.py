class a:
    def show(self):
        print(" I am from class a")
class b(a):
    def show(self):
        print(" I am from class b")
    
class c(a):
    def show(self):
        print(" I am from class c")
c1=c()
b1=b()

c1.show()
b1.show()
"""
class demo:
    def result(self):
        print("first result")
    def result(self):
        print("second result")
d=demo()
d.result()
"""