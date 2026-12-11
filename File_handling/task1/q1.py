"""
create file num.txt containing 10 numbers read the file and 
calculate 1) sum of all numbers 2)average 3) max num 4) min num
"""

# with open("num.txt","w")as numbers:
#     numbers.write("1,2,3,4,5,6,7,8,9,10")
#     numbers.close()
#     print(numbers)
with open("num.txt","r") as file :
    numbers= [int(num) for num in file.read().split(",")]
    print(numbers)


    print(f"Sum of all numbers :{sum(numbers)}")
    print(f"Average : {sum(numbers)/len(numbers)}")
    print(f"Max number : {max(numbers)}")
    print(f"Min number :{min(numbers)}")