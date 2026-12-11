import csv 

# # with open("student.csv","w",newline="") as f:
# #     w=csv.writer(f)
# #     w.writerow(["id","name","address","mo_no"]) 
# #     w.writerow([1,"om","pune",988110948])
# #     w.writerow([2,"pratik","pune",988110948])
# #     w.writerow([3,"sahil","pune",988110948])
# #     w.writerow([4,"anmol","pune",988110948])
# #     print("Data written Successfully...!")
# #     print()


# with open("student.csv","w",newline="") as f:
#     w=csv.writer(f)
#     student=[[5,"amol","pune",988110948],[6,"shree","pune",988110948],[7,"varad","pune",988110948]]
#     w.writerows(student)
#     f.close()
#     print("multiple rows are written successfully")

# with open("student.csv","r") as f:
#     r=csv.reader(f)
#     # print(type(r))
#     # data=list(r)# to access 1 record convert csv reader objrct into a

#     # print(data[1])

#     next(r) # we use this for skip header
#     counter=0
#     for row in r:
#         #print(row)
#         counter+=1
#         if counter==5:
#             # break
#             print(row)
# print("Data read successful")


with open("student.csv","r")as f :
    data=csv.DictReader(f)

    for row in data:
        print(row['id'],row['name'],row['address'])
        # print(row['name'])
        # print(row['address'])

