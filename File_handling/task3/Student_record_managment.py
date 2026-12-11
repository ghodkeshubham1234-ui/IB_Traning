class student:
    def __init__(self,id,name,branch,marks):
        self.id = id 
        self.name = name
        self.branch = branch
        self.marks = marks
    def display_records(self):
        print(f"ID : {self.id}")
        print(f"Name : {self.name}")
        print(f"Branch : {self.branch}")
        print(f"Marks : {self.marks}")

while True:
    print("1.Add Student Record\n2.Disply All Student\n3.Search Student By ID\n4.Update Student Mark\n5.Delete Student Records\n6.Exit")

    choice = int(input("\nSelect The Option : "))

    match choice:
        case 1:
            print("Enter The ID of Student: ")
            id = int(input())
            print("Enter The Name Of Student : ")
            name = input()
            print("Enter The Branch Of Student : ")
            branch = input()
            print("Enter The Marks Of Student : ")
            marks = int(input())
            with open('student_records.txt','a') as f:
                f.writelines(f"ID: {id}, Name: {name}, Branch: {branch}, Marks: {marks}\n")
            
        case 2:
            with open('student_records.txt','r') as f:
                content = f.read()
                print(content)
        case 3:
            print("Enter The ID Of Student To Search : ")
            id = int(input())
            with open('student_records.txt','r') as f:
                content = f.readlines()
                for record in content:
                    if f"ID: {id}" in record:
                        print(record)
        case 4:
            print("Enter The ID Of Student To Update : ")
            id = int(input())
            print("Enter The New Marks Of Student : ")
            marks = int(input())
            with open('student_records.txt','r') as f:
                content = f.readlines()
            with open('student_records.txt','w') as f:
                for record in content:
                    if f"ID: {id}" in record:
                        f.writelines(f"ID: {id}, Name: {record.split(',')[1].split(':')[1].strip()}, Branch: {record.split(',')[2].split(':')[1].strip()}, Marks: {marks}\n")
                    else:
                        f.writelines(record)
        case 5:
            print("Enter The ID Of Student To Delete : ")
            id = int(input())
            with open('student_records.txt','r') as f:
                content = f.readlines()
            with open('student_records.txt','w') as f:
                for record in content:
                    if f"ID: {id}" not in record:
                        f.writelines(record)
        case 6:
            break;
            

            
