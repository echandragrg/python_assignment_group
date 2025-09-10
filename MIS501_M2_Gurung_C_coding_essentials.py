# -*- coding: utf-8 -*- assessment
"""
Created on Sat Jul  1 16:12:40 2023

@author: ChandraGurung
"""
#question 1

# Get customer details
customer_details = input('Enter your name, mobile number, year of birth, current city, and email address (separated by commas): ')
name, mobile_number, year_of_birth, current_city, email_address = customer_details.split(',')

# Converting year_of_birth to integer data type
year_of_birth = int(year_of_birth) 

# Calculating age assuming the current year is 2023
age = 2023 - year_of_birth

# Checking the age of customer is more than 16 years old or not
if age > 16:
    #Displaying greeting message with customer details if age is greater than 16
    print('\nAccount created successfully!\nName: {}\nMobile Number: {}\nYear of Birth: {}\nCurrent City: {}\nEmail Address: {}\nAge: {}\nWelcome, {}!'.format(name, mobile_number, year_of_birth, current_city, email_address, age, name))
elif age<0:
    print('age can not be negative')
else:
    print('you must be more than 16 years to open an account')

#question 2
print("\n")
#getting input for the dimensions of restaurant
width_cm = float(input("Enter the width of the restaurant in centimeters: "))
length_cm = float(input("Enter the length of the restaurant in centimeters: "))

#converting dimensions to meters
width_m = width_cm / 100
length_m = length_cm / 100

#calculating the area of the restaurant
area = width_m * length_m

# Calculate the number of people that can be accommodated
people_allowed = int(area / 1.2)

#checking the occupancy which should not be more than 75
if people_allowed > 75:
    print("No of people allowed is more than 75")
else:
    print("There are total of", people_allowed, "people are allowed in the restaurant")


#question 3
print("\n")
# establishing a list for current weekend's sales and visitors
current_sales = []
current_visitors = []

# establishing a list for previous weekend's sales and visitors
previous_sales = []
previous_visitors = []

# establishing days for the weekends  
days = ["Friday", "Saturday", "Sunday"]

#input statements for current weekend's sales and visitors
current_sales = [float(input(f"Enter {day}'s sales: ")) for day in days]
current_visitors = [int(input(f"Enter the number of visitors on {day}: ")) for day in days]

#input statements for previous weekend's sales and visitors
previous_sales = [float(input(f"Enter previous {day}'s sales: ")) for day in days]
previous_visitors = [int(input(f"Enter the number of visitors on previous {day}: ")) for day in days]

#Calculating average for current weekend sales per person
current_total_sales = sum(current_sales)
current_total_visitors = sum(current_visitors)
current_average_sale = current_total_sales / current_total_visitors

#Calculating average per previous weekend sales per person 
previous_total_sales = sum(previous_sales)
previous_total_visitors = sum(previous_visitors)
previous_average_sale = previous_total_sales / previous_total_visitors

#Printing the results of both weekends
print("Current weekend's per person average sale:", current_average_sale,
      "\nPrevious weekend's per person average sale:", previous_average_sale)

#question 4
print("\n")
#Input statement for all the invoice details 
invoice_number = input("Invoice Number: ")
invoice_amount = float(input("Total Invoice amount (In Dollars): "))
tip = float(input("Amount of Tip (In Cents): "))
card_payment = float(input("Total Payment received by Card: "))
cash_payment = float(input("Total Payment received in Cash (In Dollars): "))

# Calculating the total payment made by customer
total_payment = card_payment + cash_payment

# Calculating the service charge with fixed rate of 4% on card payment
card_service_charge = card_payment * 0.04

# Calculating the total payment made by customer after service charge
total_paid = total_payment - card_service_charge

# Calculating the change to be returned
change = total_paid - invoice_amount - (tip / 100)

#printing statement on the amount to be returned or the amoung left to be paid
if change < 0:
    outstanding_amount = abs(change)
    print("Outstanding amount and need to be paid by customer:", outstanding_amount)
else:
    change_rounded = round(change, 2)
    print("Change to be returned to the customer (In Dollars) against Invoice number", invoice_number, "is:", change_rounded)

#question 5
print("\n")
#input statement for delivery address and the distance from restaurant to the address
address = input("Enter your full address: ")
distance = float(input("Enter the distance in kilometers between your address and the restaurant: "))

# Defining the delivery charge rates
charges = {
    5: 3,
    10: 6,
    15: 10
}

# Calculating the delivery charges delivery cannot be done beyond 15km
delivery_charge = None

if distance > 0 and distance <= 5:
    delivery_charge = charges[5]
elif distance > 5 and distance <= 10:
    delivery_charge = charges[10]
elif distance > 10 and distance <= 15:
    delivery_charge = charges[15]
elif distance > 15:
    print("Delivery cannot be done.")

#Printing the delivery charge
if delivery_charge is not None:
    print("Estimated delivery charge for the address", address, "is $", delivery_charge)

#question 6
print("\n")
#input statement for entering the order cost and type of order 
order_cost = float(input("Enter the order base cost in AUD: "))
order_type = int(input("Enter the order type (1 for dine in, 2 for pick up, 3 for delivery): "))

#keeping no charge for pick up
charge = 0
#8% charge(service) for dine in and 10% charge(delivery) for delivery
if order_type == 1:
    charge = order_cost * 0.08 
elif order_type == 3:
    charge = order_cost * 0.10
elif order_type<1 or order_type > 3:
    print("order type unavailable")
#calculating the total amount to be paid by customer
total = order_cost + charge

#printing the total amount paid by customer
if order_type >= 1 and order_type <= 3:
    print("Total amount to be paid: AUD", total)

#question 7
print("\n")
#input statement for temperature and the conversion your want to make
temperature = float(input("Enter the temperature: "))
conversion_form = int(input("Choose conversion form (1 - Celsius to Fahrenheit, 2 - Fahrenheit to Celsius): "))

#establishing new temperature to allocate the converted temperature
temperature2 = None
#if else condition to get given temperature to chosen form 
if conversion_form == 1:
    temperature2 = (temperature * 9/5) + 32
    print("Temperature in Fahrenheit:", temperature2)
elif conversion_form == 2:
    temperature2 = (temperature - 32) * 5/9
    print("Temperature in Celsius:", temperature2)
else:
    print("Invalid Entry.")

#question 8
print("\n")
#input statement for entering employee position and his/her monthly hours
position = input("Enter the position of the employee (chef, waiter, or delivery): ").lower()
hours_worked = float(input("Enter the number of monthly hours the employee worked: "))

#establishing pay rate for all different employee positions
pay_rate = None

if position == "chef":
    pay_rate = 40
elif position == "waiter":
    pay_rate = 30
elif position == "delivery":
    pay_rate = 25

#calculating total income after taxes (15%) if a valid position is entered 
if pay_rate is not None:
    gross_income = pay_rate * hours_worked
    tax = gross_income * 0.15
    net_income = gross_income - tax

    #printing the total monthly income after taxes
    print("Net monthly income of the employee:", net_income)
else:
    #printing invalid position on wrong entry 
    print("Invalid position.")
    
#question 9
print("\n")
#input statement for mobile number and password
mobile_number = input("Enter your mobile number: ")
password = input("Enter your password: ")
#check for if mobile number is exactly 10 digit and password is min 8 and max 10 characters 
if len(mobile_number) == 10 and 8 <= len(password) <= 10:
    print("Valid credentials")
else:
    print("Invalid credentials")
    if len(mobile_number) != 10: #invalid entry mobile number is not 10digits
        print("invalid mobile number")
    if not (8 <= len(password) <= 10): #invalid entry password is less than 8 character and more than 10 characters
        print("invalid password")  
        
