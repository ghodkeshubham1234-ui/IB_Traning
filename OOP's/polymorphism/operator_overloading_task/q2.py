"""
create a student class with name and marks overload == operator to compare two students based on their marks 
"""
class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def __eq__(self, value):
        print(self.marks == value.marks)
s=student("shubham",90)
s1=student("om",91)

if s == s1 :
    print("students have same marks")
else:
    print("students have not same marks")