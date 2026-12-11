"""
create an employee class with salary overload.
1. + operator to add  two employee salary 
2. > operator to compare two employee salary 
3. == operator to check wheter both employee are same salary .
"""

class emp:
    def __init__(self,salary):
        self.salary=salary
    def __add__(self, other):
        print(f"Salary of both employee is :{self.salary + other.salary}")
    def __gt__(self, other):
        gt_sal=self.salary > other.salary
        if gt_sal == True:
            print("Employee 1 salary is greter")
        else:
             print("Employee 2 salary is greter")
    def __eq__(self, value):
        if self.salary == value.salary:
            print("Salary of both employee are same")
        else:
            print("Salary of both employee are not same")

e=emp(50000)
e1=emp(55000)

e + e1
e > e1
e == e1