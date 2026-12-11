class Employee:
    def __init__(self,id,name,branch,basic_salary,working_days):
        self.id = id 
        self.name = name
        self.branch = branch
        self.basic_salary = basic_salary
        self.working_days = working_days
    def display_records(self):
        print(f"ID : {self.id}")
        print(f"Name : {self.name}")
        print(f"Branch : {self.branch}")
        print(f"Basic Salary : {self.basic_salary}")
        print(f"Working Days : {self.working_days}")

while True:
    print("\n================================= Employee Playroll Managment System =================================")
    print("1.Add Employee")
    print("2.Dsiplay All Employee")
    print("3.Search Employee By ID")
    print("4.Calculate Salary")
    print("5.Update Employee ")
    print("6.Delete Employee")
    print("7.Exit")
    choice = int(input("\nEnter The Choice : "))
    match choice:
        case 1:
            print("Enter The ID of Employee : ")
            id = int(input())
            print("Enter The Name Of Employee : ")
            name = input()
            print("Enter The Branch Of Employee : ")
            branch = input()
            print("Enter The Basic Salary Of Employee : ")
            basic_salary = int(input())
            print("Enter The Working Days Of Employee (ex.,26): ")
            working_days = int(input())
            if basic_salary < 0 or working_days < 0:
                print("Salary and Working Days must be positive numbers.")
            else:
                with open('employee_records.txt','a') as f:
                    f.writelines(f"ID: {id}, Name: {name}, Branch: {branch}, Basic Salary: {basic_salary},Working Days: {working_days}\n")
                print("Data Stored Successfully...!")
        case 2:
            with open('employee_records.txt','r') as f:
                content = f.read()
            if len(content) == 0 or len(content.split()) == 0:
                print("No Record Found...!")
            else:
                print("---------------------------------------------------------")
                print(content)
                print("---------------------------------------------------------")
        case 3:
            id = input("Enter ID You Want to Search Records : ")
            with open('employee_records.txt','r') as f:
                content = f.readlines()
                for record in content:
                    if f"ID: {id}" in record:
                        print(record)
        case 4:
            id = input("Enter ID You Want to Calculate Salary : ")
            with open('employee_records.txt','r') as f:
                content = f.readlines()
                for record in content:
                    if f"ID: {id}" in record:
                        # ['ID: 1, Name: om, Branch: IT, Basic Salary: 2000,Working Days: 27']
                        parts = record.split(',')
                        # ['ID: 1', ' Name: om', ' Branch: IT', ' Basic Salary: 2000', 'Working Days: 27\n']
                        basic_salary = int(parts[3].split(':')[1].strip())
                        # [' Basic Salary: 2000', 'Working Days: 27\n']
                        working_days = int(parts[4].split(':')[1].strip())
                        # ['Working Days: 27\n']
                        salary = basic_salary * working_days
                        print(f"\nSalary of Employee with ID {id} is: {salary}")
                        break
                else:
                    print("No Record Found...!")
        case 5:
            id = input("Enter ID You Want to Update Records : ")
            with open('employee_records.txt','r') as f:
                content = f.readlines()
            with open('employee_records.txt','w') as f:
                for record in content:
                    if f"ID: {id}" in record:
                        print("Enter The New Name Of Employee : ")
                        name = input()
                        print("Enter The New Branch Of Employee : ")
                        branch = input()
                        print("Enter The New Basic Salary Of Employee : ")
                        basic_salary = int(input())
                        print("Enter The New Working Days Of Employee (ex.,26): ")
                        working_days = int(input())
                        f.writelines(f"ID: {id}, Name: {name}, Branch: {branch}, Basic Salary: {basic_salary},Working Days: {working_days}\n")
                    else:
                        f.writelines(record)
        case 6:
            id = input("Enter ID You Want to Delete Records : ")
            with open('employee_records.txt','r') as f:
                content = f.readlines()
            with open('employee_records.txt','w') as f:
                for record in content:
                    if f"ID: {id}" not in record:
                        f.writelines(record)
                    else:
                        print(f"Record with ID {id} deleted successfully.")          
        case 7:
            print("Thank You For Visiting Our Application...!")
            break;

