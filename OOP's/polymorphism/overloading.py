class calculate:
    def add(self,a=10,b=20):
        print(f"Addition={a+b}")
    def sub(self,a=10,b=20,):
        print(f"Subtraction={b-a}")
    def mul(self,a=10,b=20):
            print(f"Multiply={a*b}")
    def div(self,a=10,b=20,):
            print(f"Division={a/b}")
class Addition(calculate):
    def add(self, a=10, b=20,c=30):
        print(f"Addition={a+b+c}")
class Subtraction(calculate):
    def sub(self,a=10,b=20,c=50):
            print(f"Subtraction={c-b-a}")
s=Subtraction()
a=Addition()
s.sub(5,10)
s.sub(100)

a.add()
a.add(100,200,300)