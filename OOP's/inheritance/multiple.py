class a:
    def show(self):
        print("it is in a ")
class b:
    def show(self):
        print("it is in b")
class c(b,a):
    def show(self):
        print("it is in c")
c1=c()
c1.show()
print(c.mro())

# why this happen python follows method resolution order (mro) means when we call any method with object then python  checks the order in which classes are return to find out that method that order is called as mro