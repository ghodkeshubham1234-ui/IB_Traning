class a:
    def show(self):
        print("A")
class b(a):
    def show(self):
        super().show()
        print("B")
class c(a):
    def show(self):
        super().show()
        print("C")
class d(b,c):
    def show(self):
        super().show()
        print("D")
d1=d()
d1.show()      
               