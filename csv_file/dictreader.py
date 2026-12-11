import csv
with open("student.csv","r")as f :
    data=csv.DictReader(f) # DictReader use when we want to access column record

    for row in data:
        print(row['id'],row['name'],row['address'])
        # print(row['name'])
        # print(row['address'])
