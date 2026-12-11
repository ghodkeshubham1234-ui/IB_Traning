class a:
    def show(self,a=2,b=3,c=4):
        print(a*b*c)
    def show(self,a=10,b=2):
            print(a*b)
class b(a):
     def show(self,a=10,b=1,c=1,d=2):
             print(a*b*c*d)
b1=b()
b1.show(10,10)