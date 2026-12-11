"""
Q2. Vehicle Rental Management System — 20 Marks Scenario: Develop a menu-driven application for a vehicle rental company that rents cars and bikes.
 Menu
   1. Add Car 
   2. Add Bike 
   3. Display All Vehicles 
   4. Search Vehicle
   5. Calculate Rental Cost 
   6. Exit Requirements 

    1. Add Car: Enter vehicle number, brand, rental price per day, and number of seats.
     2. Add Bike: Enter vehicle number, brand, rental price per day, and engine capacity (CC). 
     3. Display All Vehicles: Display the details of all registered cars and bikes. 
     4. Search Vehicle: Enter a vehicle number and display its details if found. 
     5. Calculate Rental Cost: Enter a vehicle number and rental days, then calculate the total rental amount. 
     6. Exit: Close the application. If the vehicle is not found or the user enters an invalid menu option, display an appropriate message. 

"""
class vehicle:
    def __init__(self,vehicle_number,brand,rental_price_per_day,number_of_seats):
        self.vehicle_number=vehicle_number
        self.brand=brand
        self.rental_price_per_day=rental_price_per_day
        self.number_of_seats=number_of_seats
    def display(self):
        print(f"vehicle_number {self.vehicle_number} brand {self.brand} rental_price_per_day {self.rental_price_per_day} number_of_seats {self.number_of_seats} ")


print("******************* Vehicle Rental Management System     *****************")
vehicles=[]
while(True):
    print("1. Add Car ") 
    print(" 2. Add Bike") 
    print("3. Display All Vehicles ")
    print("4. Search Vehicle")
    print("5. Calculate Rental Cost ")
    print("6. Exit Requirements ")
    choice = int(input("Enter your choice :"))
    match choice:
        case 1:
            print("Enter Car number :")
            vehicle_number=int(input())
            print("Enter Car brand :")
            brand=input()
            print("Enter Car rental_price_per_day :")
            rental_price_per_day=int(input())
            print("Enter Car number_of_seats :")
            number_of_seats=int(input())
            vehicles.append(vehicle(vehicle_number,brand,rental_price_per_day,number_of_seats))

        case 2:
            print("Enter Bike number :")
            vehicle_number=int(input())
            print("Enter Bike brand :")
            brand=input()
            print("Enter Bike rental_price_per_day :")
            rental_price_per_day=int(input())
            print("Enter Bike number_of_seats :")
            number_of_seats=int(input())
            vehicles.append(vehicle(vehicle_number,brand,rental_price_per_day,number_of_seats))
        case 3:
            if not vehicles:
                print("No vehicles available")
            for i in vehicles:
                i.display()
        case 4:
            vec_no=int(input("enter vehicle number"))
            for vec in vehicles:
               if vec.vehicle_number==vec_no:
                   print(vec.brand)
                   print(vec.number_of_seats)
                   print(vec.rental_price_per_day)
                
                
        case 5:
            if not vehicles:
                print("No vechicles registered")
            else:
                vec_no=int(input("Enter vechicle number:"))
                for vec in vehicles:
                    if vec.vehicle_number==vec_no:
                        
                        days=int(input("enter no of days"))
                        rental_cost=vec.rental_price_per_day * days
                        print(f" Vehicle brand : {vec.brand} rental_price_per_day : {vec.rental_price_per_day} rental_cost {rental_cost}")
                    else:
                        break



        case 6:
            print("Thank you ......! visit again......!")
            break


