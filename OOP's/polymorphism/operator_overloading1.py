class stud:
    def __init__(self,marks):
        self.marks=marks
    def __add__(self,other):
        return self.marks + other.marks
    def __sub__(self,other):
        return self.marks - other.marks
    def __eq__(self,other):
        return self.marks == other.marks
        

s=stud(95)

s1=stud(90)
s2=stud(95)

print(s + s1)
print(s-s1)

print(s == s1)
print(s == s2)
