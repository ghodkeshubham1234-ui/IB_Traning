"""
Problem Statement:

A movie theatre has a limited number of tickets available for a particular movie. Multiple customers are trying to book tickets at the same time.

Develop a Python program to manage ticket bookings and ensure that the available ticket count is updated correctly.

Requirements:
Initially, the theatre has 20 available tickets.

Create a function to process ticket bookings for different customers.

The function should accept the following details:

Customer Name

Number of Tickets Required

Create multiple threads to represent different customers booking tickets simultaneously.

Each customer should be able to book tickets only if the required number of tickets is available.

If the booking is successful, update the available ticket count.

If sufficient tickets are not available, display an appropriate booking failure message.

Ensure that two customers cannot book the same available tickets simultaneously.

Display the customer name, number of tickets booked, and remaining tickets after each successful booking.

After all threads have completed execution, display the total number of tickets booked and the remaining tickets.

Customer Booking Details
Customer Name	Tickets Required
Rahul	5
Priya	4
Amit	7
Sneha	3
Karan	4
Neha	2
Expected Output
The output order may vary depending on thread execution.

Rahul successfully booked 5 tickets.
Remaining Tickets: 15

Priya successfully booked 4 tickets.
Remaining Tickets: 11

Amit successfully booked 7 tickets.
Remaining Ticketsg Tickets: 4

Sneha successfully booked 3 tickets.
Remainin: 1

Karan - Booking Failed. Tickets not available.

Neha - Booking Failed. Tickets not available.

--------------------------------
Total Tickets Booked: 19
Remaining Tickets: 1
--------------------------------
"""

import threading 
import time 
lock=threading.Lock()
total_ticket=20
available_seat=total_ticket
def tic_book(name,no_of_tickets):
    global available_seat
   
    with lock:
        if no_of_tickets <= available_seat:
            print(f"{name}  successfully booked {no_of_tickets} tickets")
            available_seat=available_seat - no_of_tickets
            print(f"Remaining Tickets: {available_seat}")
            time.sleep(1)
        else:
            print(f"{name} - Booking Failed. Because only {available_seat} Tickets are available  you are trying to book {no_of_tickets} tickets.")
            print("Available tickets",available_seat)
            time.sleep(1)
t1=threading.Thread(target=tic_book,args=("Rahul",5))
t2=threading.Thread(target=tic_book,args=("Priya",4))
t3=threading.Thread(target=tic_book,args=("Amit",7))
t4=threading.Thread(target=tic_book,args=("Sneha",3))
t5=threading.Thread(target=tic_book,args=("Karan",4))
t6=threading.Thread(target=tic_book,args=("Neha",2))

t1.start()
t2.start()
t3.start()
t4.start()
t5.start()
t6.start()

t1.join()
t2.join()
t3.join()
t4.join()
t5.join()
t6.join()

print("--------------------------------")
print(f"Total Tickets Booked: {total_ticket}")
print(f" Remaining Tickets: {available_seat}")
print("--------------------------------")

    