"""class parent :
    def show(self):
        print("Its a parent class method")
class child(parent):
    def show1(self):
        print("Its a child class method")
class child1(parent):
    def show2(self):
        print("Its a child1 class method")
c1=child1()
c1.show()
c1.show1()
c1.show2()
"""

class person :
    def deatail(self,a):
        print("Nmae of Employee :",a)
class emp(person):
    def salary(self,b):
        print(f"salary is : {b}")
class treaner(emp):
    def  show(self):
        print("teach python programming language")
t1=treaner()
t1.deatail("Shubham")
t1.salary(50000)
t1.show()


# diff bet single and multilevel with example