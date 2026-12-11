from abc import ABC ,abstractmethod
class employee(ABC):
  
    def __init__(self,name,emp_id):
        self.name=name
        self.emp_id=emp_id
    @abstractmethod
    def calculate_salary(self):
        pass
    def display(self):
        print(self.name)
        print(self.emp_id)
class perment_employee(employee):
    def calculate_salary(self):
        return 500000
class contract_employee(employee):
    def calculate_salary(self):
        return 30000
s=contract_employee("om",101)
# print(s.name)
# print(s.emp_id)
s.display()
print(s.calculate_salary())
a=perment_employee("Shubham",111)
# print(s.name)
# print(s.emp_id)
a.display()
print(a.calculate_salary())

