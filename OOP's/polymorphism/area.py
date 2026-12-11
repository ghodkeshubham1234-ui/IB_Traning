class a:
    def area(self):
        r=int(input("Enter radius"))
        print(f"Area of Circle:{3.14*r*r}")
class b(a):
    def area(self):
        b=int(input("Enter breadth"))
        h=int(input("Enter height"))
        print(f" Area of trangle: {0.5*b*h}")
class c(a):
        def area(self):
            w=int(input("Enter widht"))
            l=int(input("Enter length"))
            print(f" Area of square: {w*l}")
c1=c()
b1=b()
b1.area()