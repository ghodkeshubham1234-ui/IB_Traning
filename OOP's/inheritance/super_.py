class person:
    def __init__(self,name):
        self.name=name
class student(person):
    def __init__(self, name,marks):
        self.marks=marks
        super().__init__(name)
        #person.__init__(self,name)
    def display(self):
        print(f"Name : {self.name} \n Marks : {self.marks}")
s1=student("Shubham",90)
s1.display()