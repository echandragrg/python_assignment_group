#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jul 10 18:49:38 2023

@author: maximilian
"""

import re
from datetime import datetime
userdata = []
#pattern repeated more than once
def is_valid_password(psswrd):
    return re.match(r"^(?=.*[A-Z])(?=.*[@&])(?=.*\d).+$", psswrd)
#sign up task 2a 
def signup():
    name = input("Please enter your name: ")
    ph_no = input('Please enter your phone number: ')
    
    if not re.match(r"^0\d{9}$", ph_no):
        print("Your Phone Number should begin with 0 and be 10 digits long")
        return
    dob = input('Please enter your dob (in format dd/mm/yyyy): ')
    date_re = re.compile(r"([0-2]\d|3[01])/(0\d|1[0-2])/([12]\d{3})")
    if not date_re.fullmatch(dob):
        print("You have entered the Date of Birth in an invalid format.")
        print("Please start again.")
        return
    format = "%d/%m/%Y"
    dob = datetime.strptime(dob, format)
    age = 2023 - dob.year
    if age < 18:
        print("You must be at least 18 to Signup.")
        print("Please start again.")
        return
    psswrd = input('Please enter your password: ')
    if not is_valid_password(psswrd):
        print("Wrong password format. Password must contain alphabets with first capital, @ or &, and should end with a numeric.")
        return
    con_psswrd = input('Please confirm your password: ')
    if psswrd != con_psswrd:
        print("Your passwords do not match. Please start again.")
        return
    person = [name, ph_no, psswrd, dob]
    userdata.append(person)
    print("You have Successfully Signed up.")
    
#reset password on option after login task 2c-> part 1
def reset_password_on_option(user):
    while True:
        print('Please enter 1 to signout')
        print('Please enter 2 to reset password')
        option2 = input('Welcome, please input your option: ')

        if option2 == '1':
            print("You have signed out successfully.")
            return
        elif option2 == '2':
            new_password = input("Enter new password: ")
            if not is_valid_password(new_password):
                print("Wrong password format. Password must contain alphabets with first alphabet capital, @ or &, and should end with a numeric.")
                continue

            confirm_password = input("Enter confirm password: ")
            if new_password != confirm_password:
                print("Passwords do not match.")
                continue
            user[2] = new_password
            print("Password has been changed.")
            return
        else:
            print("Invalid option. Please try again.")
            
#reset password on failed login task 2c-> part 2
def reset_password_fail_login():
    r_name = input("Enter username:")
    r_dob = input("Enter date of birth (dob): ")

    for user in userdata:
        if user[0] == r_name and user[3] == r_dob:
            new_password = input("Enter new password: ")
            if not is_valid_password(new_password):
                print("Wrong password format. Password must contain alphabets with first alphabet capital, @ or &, and should end with a numeric.")
                return

            confirm_password = input("Enter confirm password: ")
            if new_password != confirm_password:
                print("Passwords do not match.")
                return

            user[2] = new_password
            print("Password has been changed.")
            return

    print("Username or dob is incorrect.")

#task 2b sign in 
def signin():
    reset = 3
    while reset > 0:
        username1 = input("Please enter your Username (Mobile Number): ")
        userpass1 = input("Please enter your password: ")
        for user in userdata:
            if user[1] == username1 and user[2] == userpass1:
                print("You have successfully Signed in.")
                print("Welcome {}".format(user[0]))
                reset_password_on_option(user)
                return
        reset =reset - 1
        print("Invalid username or password,",reset," attempts remaining:")
    else:
        print("Max attempt reached.")
        reset_password_fail_login()
#task 1
while True:
    print('Please enter 1 to signup')
    print('Please enter 2 to signin')
    print('Please enter 3 to Quit')
    options = input('Welcome, please input your option: ')

    if options == '1':
        signup()
    elif options == '2':
        signin()
    elif options == '3':
        break
    else:
        print("invalid, try again.")
