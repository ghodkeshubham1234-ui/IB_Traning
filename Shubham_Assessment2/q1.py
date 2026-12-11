"""
Q1. Student Result Management System — 10 Marks
Create a program to manage student results.
● Create a Student class with name, roll number and marks in three
subjects.
● Use __init__, self and instance methods.
● Calculate total, percentage and grade.
● Store multiple student objects in a list.
● Use a function with *args to accept multiple student objects.
● Display students scoring above 75%.
● Use a lambda function to sort students by percentage.
● Validate marks between 0 and 100
"""
class Student :
    def __init__(self,name,roll_no,*marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
        self.total = 0
        self.percentage = 0
    def marks_calculation(self):
        self.total = sum(self.marks)
        self.percentage = self.total / len(self.marks)
        if self.percentage < 35:
            return (self.total,self.percentage,"Fail")
        else:
            if self.percentage < 60:
                return (self.total,self.percentage,"Second Class")
            elif self.percentage < 75:
                return (self.total,self.percentage,"First Class")
            else:
                return (self.total,self.percentage,"First Class Distenctions")
    
    def disply_student(self):
        print("*********************** Student Details ***********************")
        print(f"Student Name : {self.name}")
        print(f"Student Roll No : {self.roll_no}")
        print(f"Student Marks : {self.marks}")
        print(f"Student Percentage : {self.percentage}")
    def disply_marks(self):
        print("*********************** Student Marks Details***********************")
        print(f"Student Marks : {self.marks}")
        marks_summmary = self.marks_calculation()
        print("Total Marks : ",marks_summmary[0])
        print("Percentage : ",marks_summmary[1])
        print("Grade : ",marks_summmary[2])

stu_details = []

# stu1 = Student("shubham",1,70,80,90)
# stu1.disply_student()
# stu1.disply_marks()

print("*********************** Student Result Management System ***********************=")
while True:
    print()
    print("1.Create Student ")
    print("2.Display Student ")
    print("3.Display Student Marks Summary")
    print("4.students scoring above 75%.")
    print("5.Exit")
    choice = int(input())
    match choice:
        case 1:
            print("\nEnter The Name Of Student : ")
            name = input()
            print("Enter The Roll No Of Student : ")
            roll_no = int(input())
            print("Enter The Marks Of 3 subjects : ")
            mark1 = int(input())
            mark2 = int(input())
            mark3 = int(input())
            stu_details.append(Student(name,roll_no,mark1,mark2,mark3))
        case 2:
            print("Enter The Roll No Of Student Details : ")
            roll = int(input())
            for stu in stu_details:
                if stu.roll_no == roll:
                    stu.marks_calculation()
                    stu.disply_student()
        case 3:
            print("Enter The Roll No Of Student Marks Details : ")
            roll = int(input())
            for stu in stu_details:
                if stu.roll_no == roll:
                    stu.disply_marks()
        case 4:
            print("*********************** Students Details of Above 75% ***********************")
            above_75 = lambda stu: stu.percentage > 75
            for stu in stu_details:
                stu.marks_calculation()
            for stu in filter(above_75, stu_details):
                stu.disply_student()
        case 5:
            print("Thank You !")
            break