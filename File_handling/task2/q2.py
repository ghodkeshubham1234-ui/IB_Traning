"""
create student.txt file add 5 students name append 3 student names then read 
all student name and count total no of students
"""

# with open("student.txt","w") as file:
#     file.write("Shubham,om,sahil,yash,abc")

# with open("student.txt","a") as file:
#     file.write(",pratik,shankar,vijay")
#print(file)


with open("student.txt","r") as  word:
    count=[len(w) for  w in word.read().split(",")]
    print(len(count))

