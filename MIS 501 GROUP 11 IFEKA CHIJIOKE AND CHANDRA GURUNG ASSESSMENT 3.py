import re
from datetime import datetime
count = 1
class USER():
    def __init__(self,users='',login_user=''):
        self.users = []    
        self.login_user = None
    def signup(self):#task 1.1 sign up
        name = input("Please enter your name: ")
        if not re.match(r"^[a-zA-Z\s]+$", name):
            print("Name should only contain alphabets")
            return
        address = input("Please enter your address or press enter to skip: ")
        ph_no = input('Please enter your phone number: ')
        for person in self.users:  # Check against users stored in the class
            if person[2] == ph_no:
                print("Phone number already exists")
                return
        if not re.match(r"^0[1-9]\d{8}$", ph_no):
            print("Your Phone Number should begin with 0 and be 10 digits long")
            return
        dob = input('Please enter your dob (in format dd/mm/yyyy): ')
        date_re = re.compile(r"([0-2]\d|3[01])/(0\d|1[0-2])/([12]\d{3})")
        if not date_re.fullmatch(dob):
            print("You have entered the Date of Birth in an invalid format.")
            print("Please start again.")
            return
        dob_format = "%d/%m/%Y"  # Change format to match user input
        dob = datetime.strptime(dob, dob_format)
        age = datetime.now().year - dob.year  # Calculate age based on current year
        if age < 18:
            print("You must be at least 18 to Signup.")
            print("Please start again.")
            return
        psswrd = input('Please enter your password: ')
        if not re.match(r"^(?=.*[A-Z])(?=.*[@&])(?=.*\d).+$", psswrd):
            print("Wrong password format. Password must contain alphabets with first capital, @ or &, and should end with a numeric.")
            return
        con_psswrd = input('Please confirm your password: ')
        if psswrd != con_psswrd:
            print("Your passwords do not match. Please start again.")
            return
        person = [name, address, ph_no, psswrd, dob]
        self.users.append(person)  # Append to the class's user list
        print("You have Successfully Signed up.")
    def signin(self): #task 1.2 signin for max failed attempt the login session exits to the main menu
        reset = 3
        while reset > 0:
            username1 = input("Please enter your Username (Mobile Number): ")
            userpass1 = input("Please enter your password: ")
            for user in self.users:
                if user[2] == username1 and user[3] == userpass1:
                    self.login_user = user  # Store the login_user as an instance variable
                    print("You have successfully Signed in.")
                    print("Welcome {}".format(user[0]))
                    return self.login_user
            reset -= 1
            print("Invalid username or password,", reset, "attempts remaining.")
        else:
            print("Max attempts reached.")
    
        
class RESTAURANT(USER): #has restaurant related functions
    def __init__(self,users='',login_user=''):
        super().__init__(users,login_user)
        self.meals = [[1, "Noodles", 2], [2, "Sandwich", 4], [3, "Dumplings", 6],
                      [4, "Muffins", 8], [5, "Pasta", 10], [6, "Pizza", 20]]
        self.drink = [[1, "Coffee", 2],[2, "Colddrink", 4],[3, "Shake", 6]]     #list of drinks menu
        self.orders = [] 
        self.dinein = []
        self.pickup = []
        self.delivery = []
        self.login_user = login_user  
    def generate_order_id(self):
       global count 
       order_id = f"A{count:03d}"
       count +=1
       return order_id
    def save(self, order, login_user, order_det):
        order_id = self.generate_order_id()
        order.append(order_id)
        if order[0] == 1:
            self.dinein.append(order_det)
        elif order[0] == 2:
            self.pickup.append(order_det)
        elif order[0] == 3:
            self.delivery.append(order_det)
    def menu(self): # display of available meal in the menu
       
        meals = self.meals
        
        i = 0
        while i<len(meals):
            print("Enter "+ str(meals[i][0])+" "+"for "+ str(meals[i][1])+"     "+"Price AUD "+str(meals[i][2]) )
            i+=1
        print("Enter "+ str(len(meals)+1)+" for Drinks Menu:")
         
    
    def drinks(self):   # displays available drink in the drink menu
        drink = self.drink

        i = 0
        while i<len(drink):
            print("Enter "+ str(drink[i][0])+" "+"for "+ str(drink[i][1])+"     "+"Price AUD "+str(drink[i][2]) )
            i+=1
        print("Enter "+ str(len(drink)+1)+" for Checkout:")
    def charge(self, order, login_user):
        total_charge = 0
        for item in order[1:]:
            total_charge += item[2]  
        return total_charge
    

        print("Order saved successfully!")
    def payment(self, order, login_user):   
            
            first_charge = self.charge(order, login_user)
            if order[0] == 3:
                add = login_user[0][1]
                if add == '':
                    print("You have not mentioned your address, while signin up. Please Enter Y if would like to enter your address. Enter N if you would like to select other mode of order.")
                    reply = input('').capitalize()
                    if reply == "Y":
                        address = input("Please enter address: ")   # ADDRESS REQUEST FOR DELIVERY OPTION IF USER HAS NO ADDRESS ON RECORD
                        login_user[0][1] = address
                        username = login_user[0][0]
                        password = login_user[0][3]
                        i = 0
                        usersLen = len(self.users)
                        while i < usersLen:
                            userName = self.users[i][0] # FINDING A SINGLE USER DETAIL WITH THE LIST OF LISTS
                            passWord = self.users[i][3]
                            if userName == username and passWord ==  password:
                                self.users[i] = login_user[0]
                            
                            else:
                                print("error")
                            i += 1
                        
                        self.payment(order, login_user)    
                    ##elif reply == "N":
                        print("Enter 1 for Dine in")
                        print("Enter 2 for Seif Pickup")
                        print("Enter 3 for Home Delivery")
                        rep = eval(input(""))
                        if rep == 1:        # REPRESENTING DINE IN ORDER AS 1
                            order[0] = 1
                        elif rep == 2:      # REPRESENTING PICKUP ORDER AS 2
                            order[0] = 2
                        elif rep == 3:      # REPRESENTING DELIVERY ORDER AS 3
                            order[0] = 3        
                        self.payment(order, login_user)
                else:
                    
                    print("Your total payable amount is: ", first_charge, "and there will be an additional charges for delivery." )
                    order_det = []
                    date_of_del = input("Date of Delivery: ")#B- Proceeding with the Order
                    time_of_del = input("Time of Delivery: ")
                    dist_res = (eval(input("Distance from the Restaurant(In Kms): ")))
                    order_type ="Delivery"
                    if dist_res in range(0,6):
                        ser_charge =  5
                        order_id = self.generate_order_id()
                        order_det.append(order_id)
                        order_det.append(first_charge+ser_charge)
                        order_det.append(date_of_del)
                        order_det.append(time_of_del)
                        order_det.append(dist_res)
                        order_det.append(order_type)
                        self.save(order, login_user, order_det)   
                        print("Thank You for entering the details, Your Booking is confirmed. Delivery charge of ", ser_charge,"AUD")
                    elif dist_res in range(6,11):
                        ser_charge = 10
                        order_id = self.generate_order_id()
                        order_det.append(order_id)
                        order_det.append(first_charge+ser_charge)
                        order_det.append(date_of_del)
                        order_det.append(time_of_del)
                        order_det.append(dist_res)
                        order_det.append(order_type)
                        self.save(order, login_user, order_det)   
                        print("Thank You for entering the details, Your Booking is confirmed. Delivery charge of ", ser_charge,"AUD")
                    elif dist_res in range(11,15):
                        ser_charge = 18
                        order_id = self.generate_order_id()
                        order_det.append(order_id)
                        order_det.append(first_charge+ser_charge)
                        order_det.append(date_of_del)
                        order_det.append(time_of_del)
                        order_det.append(dist_res)
                        order_det.append(order_type)
                        self.save(order, login_user, order_det)   
                        print("Thank You for entering the details, Your Booking is confirmed. Delivery charge of ", ser_charge,"AUD")
                    elif dist_res>=15:
                        print("Apologies we do not deliver to this location")
                    
            elif order[0] == 1:
            
                    order_det=[]
                    serv_charge = 0.15*first_charge
                    ser_charge = round(serv_charge,2)
                    main_charge = first_charge + ser_charge
                    print("Your total payable amount is: ", main_charge, "inclusing AUD ", ser_charge, "for Service Charges")
                    print("Please Enter the following details")
                    no_of_per = input("Number of Persons: ")#B- Proceeding with the Order
                    dat_of_visit = input("Date of Visit: DD/MM/YYYY: ")
                    time_of_visit = input("Time of Visit: HH:MM: ")
                    order_id = self.generate_order_id()
                    order_type = "dinein"
                    order_det.append(order_id)
                    order_det.append(main_charge)
                    order_det.append(dat_of_visit)
                    order_det.append(time_of_visit)
                    order_det.append(no_of_per)
                    order_det.append(order_type)
                    self.save(order, login_user, order_det)
                    print("Thank You for entering the details, Your Booking is confirmed.")
        
                    
            elif order[0] == 2:
                order_det = []
                print("Your total payable amount is: ", first_charge, "AUD.")
                print("Please Enter the following details")
                
                dat_of_pick = input("Date of Pickup: DD/MM/YYYY: ")#B- Proceeding with the Order
                time_of_pick = input("Time of Pickup: HH:MM: ")
                name_of_per = input("Name of Person Picking up: ")
                order_id = self.generate_order_id()
                order_type = "pickup"
                order_det.append(order_id)
                order_det.append(first_charge)
                order_det.append(dat_of_pick)
                order_det.append(time_of_pick)
                order_det.append(name_of_per)
                order_det.append(order_type)

                self.save(order, login_user, order_det)
                print("Thank You for entering the details, Your Booking is confirmed.")
        
   
    

    def order_Func(self, order, login_user):
        while True:
            self.menu()# calling show menu function for showing the available which is the 3rd out of 2.1
            response = eval(input(""))
            
            if response == 7:
                print(order)
                self.drinks()#calling show drinks menu which is 4th output for 2.1
                drreply = eval(input(""))  
        
                if drreply == 4:
                    print(order)
                    print("Enter Y to Proceed to payment or N to cancel order or C to continue ordering")
                    checkoutreply = input("").capitalize()
                    if checkoutreply == "Y":
                        self.payment(order, login_user)
                        break
                    elif checkoutreply == "N":
                        order.clear()
                        break
                    elif checkoutreply == "C":
                        continue
                elif drreply in range(1, 4):
                    i = 0
                    while i < len(self.drink):
                        if (i+1) == drreply:
                            order.append(self.drink[i])
                            break
                        else:
                            i += 1
            elif response in range(1, 7):
                i = 0
                while i < len(self.meals):
                    if (i+1) == response:
                        order.append(self.meals[i])
                        break
                    else:
                        i += 1 

    
    def onlineorder(self, order, login_user):
        print("Enter 1 for Self Pickup.")
        print("Enter 2 for Home Delivery")
        print("Enter 3 to go to Previous Menu")
        response = eval(input("Enter your Choice"))
        if response == 1:
            order.append(2)
            self.order_Func(order,login_user)
        elif response == 2:
            order.append(3)
            self.order_Func(order,login_user)
        elif response == 3:
            self.Order()
            
    def Order(self, login_user=''):   # order function for chosing order
        order = []                 # list for order requested by user
        print("Please Enter 1 for Dine in")
        print("Please Enter 2 for Order Online")
        print("Please Enter 3 to go to Login Page")
        response = eval(input("Enter your Choice:"))
        
        
        if response == 1:
            order.append(1)
            self.order_Func(order, login_user)
                                 
        elif response == 2:
            self.onlineorder(order, login_user)
        elif response == 3:
            pass #change to go to login page 
class ADMIN(RESTAURANT):
    def __init__(self,users='',login_user=''):
        super().__init__(users,login_user)
        self.meals = [[1, "Noodles", 2], [2, "Sandwich", 4], [3, "Dumplings", 6],
                      [4, "Muffins", 8], [5, "Pasta", 10], [6, "Pizza", 20]]
        self.drink = [[1, "Coffee", 2],[2, "Colddrink", 4],[3, "Shake", 6]]     #list of drinks menu
        self.orders = [] 
        self.dinein = []
        self.pickup = []
        self.delivery = []
        self.login_user = login_user
            
    def display_statistics(self):
        
        print("Please enter the option to print the statistics.")
        print("1 - All Dine in Orders.\n2 - All Pick up Orders.\n3 - All Deliveries.\n4 - All Orders (Ascending Order).\n5 - Total Amount Spent on All Orders.\n6 - To go to the Previous Menu")
        option3 = int(input("Enter your option:"))#Task 3: Summary of Transaction

        if option3 < 1 or option3 > 6:
            print("The option is not available.")
            return

        if option3 == 1:
            print("Order ID\tDate\t\tTotal Amount Paid\tType of Order")
            for order in self.dinein:
                print(f"{order[0]}\t\t{order[2]}\t\t\t{order[1]}\t\t\t{order[5]}")
        elif option3 == 2:
            print("Order ID\tDate\t\tTotal Amount Paid\tType of Order")
            for order in self.pickup:
                print(f"{order[0]}\t\t{order[2]}\t\t\t{order[1]}\t\t\t{order[5]}")
        elif option3 == 3:
            print("Order ID\tDate\t\tTotal Amount Paid\tType of Order")
            for order in self.delivery:
                print(f"{order[0]}\t\t{order[2]}\t\t\t{order[1]}\t\t\t{order[5]}") 
        elif option3 == 4:
            all_orders = self.dinein + self.pickup + self.delivery
            all_orders.sort(key=lambda x: x[0])
            print("Order ID\tDate\t\tTotal Amount Paid\tType of Order")
            for order in all_orders:
                print(f"{order[0]}\t\t{order[2]}\t\t\t{order[1]}\t\t\t{order[5]}")   
        elif option3 == 5:
            total_spent = 0
            for order in self.dinein + self.pickup + self.delivery:
                total_spent += order[1]  # Assuming total amount is the third element
            print("Total amount spent on all orders AUD:", total_spent)
        elif option3 == 6:
            return
user = USER()
restaurant = RESTAURANT()
admin = ADMIN()
while True:
    print('Please enter 1 to signup')
    print('Please enter 2 to signin')
    print('Please enter 3 to Quit')
    options = input('Welcome, please input your option: ')

    if options == '1':
        user.signup()
    elif options == '2':
        if user.signin():
            while True:
                print('Please enter 1 to order')
                print('Please enter 2 to show statistics')
                print('Please enter 3 to logout')
                sub_options = input('Please input your option: ')
                if sub_options == '1':
                    restaurant.Order()
                elif sub_options == '2':
                    admin.display_statistics()
                elif sub_options == '3':
                    break
                else:
                    print("Invalid option, try again.")
    elif options == '3':
        break
    else:
        print("invalid, try again.")
        

        





    
        
