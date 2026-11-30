import math
# print("Hello World!")

# a =10
# b= 20
# if a > b:
#     print("A is greater than B")
# elif b > a:
#     print("B is greater than A")
# age = int(input("Enter your age: "))
# criteriaAge = 18
# if age >= criteriaAge:
#     print("You are eligible to vote.")
# else:
#     print("You are not eligible to vote.")

# min_balance = 2000
# current_balance = 8000 #int(input("Enter your current balance: "))
# withdraw_amount = int(input("Enter the amount you want to withdraw: "))

# if withdraw_amount > current_balance:
#     print("Insufficient balance.")
# else:
#     new_balance = current_balance - withdraw_amount
#     if new_balance < min_balance:
#         print("Withdrawal denied. Minimum balance requirement not met.")
#     else:
#         print("Withdrawal successful.")
#         print(f"New balance: {new_balance}")

# a = 10
# b = 20

# choice = input("Enter + for addition, - for subtraction, * for multiplication, / for division: ")

# match choice:
#     case "+":
#         result = a + b  
#         print(f"Result of addition: {result}")
#     case "-":
#         result = a - b
#         print(f"Result of subtraction: {result}")
#     case "*":
#         result = a * b 
#         print(f"Result of multiplication: {result}")
#     case "/":
#         result = a / b
#         print(f"Result of Division: {result}")
#     case _:
#         print("Invalid choice")

# Balance = 10000

# while isRunning := True:
#     choice = input("Enter 's' for show balance, 'd' for deposit or 'w' for withdrawal and Enter e for Exit: ")
#     match choice:
#         case "s":
#             print(f"Your current balance is: {Balance}")
#         case "d":
#             deposite_amount = int(input("Enter the amount you want to deposite: "))
#             Balance += deposite_amount
#             print(f"Deposite successful. NewBalance is; {Balance}")
#         case "w":
#             withdraw_amount = int(input("Enter the amount you want to withdraw: "))
#             if withdraw_amount > Balance:
#                 print("Insufficient balance.")
#             else:
#                 Balance -= withdraw_amount
#                 print(f"Withdraw successfully. New Balance is {Balance}")
#         case "e":
#             print("Exiting the program.")
#             isRunning = False
#             break
#         case _:
#             print("Invalid choice")
# try: 
#     num = int (input("Enter any number to devide 100: "))
#     result = 100 / num

#     print("The result is:", result)
# except ZeroDivisionError:
#     print("You can not devivide by zero !!.")
# except ValueError:
#     print("Please Enter a number !!!")
# except NameError:
#     print("Variable 'result' is not defined.")
# except Exception as e:
#     print("An unknown error occurred:", str(e))
# finally:
#     print("Program execution completed.")

# for x in range(5):
#     print("Hello World")
#     print(x)
# try:
#     num = int(input("Enter a number: "))
#     for x in range(1, 11):
#         print(f"{num} x {x} = {num * x}")
# except ValueError:
#     print("Please enter a valid integer.")
# sum = 0
# for x in range(0,101, 5):
#     sum += x

# print(f"The sum is : {sum}")

# students = ["Alice", "Bob", "Charlie", "David"]
# print(students[2])
# students[1] = "Boba"
# for student in students:
#     print(student)

# employees = ["Alice", "Bob", "Charlie", "David"]
# print("Initial list of employees:")
# for employee in employees:
#     print(employee)
# print("Adding Ram and Shyam")
# employees.append("Ram")
# employees.insert(2, "Shyam")
# print(employees)
# employees.remove("Bob")
# print("After removing Bob in the list:", employees)

# print("Final list:")
# for employee in employees:
#     print(employee)

# students = {
#     "roll_number": 12,
#     "name": "Mahendra",
#     "age": 100,
#     "age": 99,
#     "total_marks": 101
# }
# print("Initial Dictionary:", students)
# students["age"] = 100
# print("Updated Dictionary:", students)
# print("Initial Dictionary:", students)
# roll = students["roll_number"]
# print("Roll Number: ", roll)
# roll = students.get("roll_number")
# print("Roll Number with get(): ", roll)

# students["college"] = "S.C.O.E"
# print("Dictionary after adding college:", students)

# all_keys = students.keys()
# print("Keys in the dict:", all_keys)
# print("Values in the dict:", students.values())
'''
print(students)
print(students.items())

for key, value in students.items():
    print(key, ":", value)'''

# A = int(input("Enter value A = "))
# B = int(input("Enter value B = "))
# C = int(input("Enter value C = "))
# if A > B and A > C:
#     print(f"A = {A} is greater than B and C")
# elif B > A and B > C:
#     print(f"B = {B} is greater than A and C")
# else:
#     print(f"C = {C} is greater than A and B")
# print("Before swappig: A = ", A, "B = ",B)

# temp = A
# A = B
# B = temp
# print("After swappig: A = ", A, "B = ",B)

# Temp = int(input("Enter the tempp in celcius: "))

# Fahreneit = (Temp * 9 / 5) + 32
# print("The temp in fahrenheit is: ", Fahreneit)

# Text = "HELLO I am unkown"
# vowels = "aeiou"
# uvowel = []
# count = 0

# for char in Text.lower():
    
#     if char in vowels and char not in uvowel:
#         uvowel.append(char)
#         count +=1

# # print("The vowels are repeated: ", count)
# # print("and unique vowels are: ", uvowel)

# list = [12,32,4,52,5,80,23,5,3,42,19,4,416,25,434,52,53,7,16,0]
# # new_list = []
# # for i in list:
# #     if i % 5 == 0:
# #         new_list.append(i)

# # print("The numbers that you can devide by 5 are: ",new_list)

# ## SETS IN PYTHON
# print(list)
# set = set(list)
# print(set)

# year = int(input("Enter the Year(3000 < limit > 999): "))
# if year < 3000 and year > 1000:
#         if  (year % 4 == 0 and year % 100 != 0) or year % 400 ==0:
#             print("Year: ", year, "is leap year")
#         else:
#             print("this year is not a leap year")
# else:
#     print("not a valid year!!")
# row = 5
# for rows in range(1, row+1):
#     for num in range(rows):
#         print("*", end="")
#     print("\n")


# for i in range(1, row+1):
#     spaces = " " * (rows-i)
#     starts = "*" * (2* i -1)
#     print(spaces + starts)

# num = int(input("Enter a Number: "))
# rev_num = 0
# while True:
#     if (num == 0):
#         break
#     else:
#         digit = num % 10
#         num = num // 10
#         rev_num = rev_num *10 + digit

# print(rev_num)

# num1 = int(input("Enter the beggining number: "))
# num2 = int(input("Enter the ending number: "))
# sum = 0

# for i in range(num1, num2+1):
#     sum += i

# print(sum)

list = [12,352,63,4,52,5,80,23,5,3,42,19,4,416,25,4146,4,37,610,434,52,53,7,16,0]

# largest = list[0]

# for num in list:
#     if num > largest:
#         largest =num

# print("the greatest number is : ", largest) 

# print

# EvenCount = 0
# OddCount = 0
# NotOddOrEven =0


# for i in list:
#     if i == 0 or i == 1:
#             NotOddOrEven+=1
#     elif i % 2 == 0:
#         EvenCount+=1
#     else:
#         OddCount+=1

# print(f"Even Count is:{EvenCount}\nOdd Count is:{OddCount}\nOthers are:{NotOddOrEven}")

# a = int(input("Enter First number: "))
# b = int(input("Enter Second number: "))

# choice = int(input("Enter 1 for addition, 2 for subtraction, 3 for multiplication, 4 for division: "))

# def add(a, b):
#     print("Addtion: ", a+b)
# def sub(a, b):
#     print("Subtraction:", a-b)
# def div(a, b):
#     print("Division: ", a/b)
# def mul(a, b):
#     print("Multiplication:", a*b) 

# match choice:
#     case 1:
#         add(a, b)
#     case 2:
#         sub(a, b)
#     case 3:
#         mul(a, b)
#     case 4:
#         div(a, b)
#     case _:
#         print("Invalid choice")

# rad = int(input("Enter the radadius: "))
# def circle_area(radius):
#     return math.pi * (radius**2)

# area = circle_area(rad)
# print("The radius of the circle is: ", area)

# rate = 5
# principle = int(input("Enter printcipal amount: "))
# time = int(input("Enter time in year: "))

# def si(p, r, t):
#     interest = (p * r * t) / 100
#     return interest

# si = si(principle, rate, time)
# print("the SI with 5% rate is : ", si)
# print("And th total amount is : ", principle + si)

# country_capitals = {
#     "USA": "Washington, D.C.",
#     "Canada": "Ottawa",
#     "India": "New Delhi",
#     "Japan": "Tokyo",
#     "Nepal": "Kathmandu"
# }

# print("Country name: ",country_capitals.keys())
# print("And their capitals: ",country_capitals.values())

# def getCapital(countries, country):
#     capital = countries.get(country)
#     print(f"The capital of {country} is : {capital}")

# getCapital(country_capitals, "India")

students = {
    "Rahul": 85,
    "Amit": 90,
    "Priya": 78,
    "Sneha": 95,
    "Rohan": 88
}

def getMarks(students, name):
    marks = students.get(name)
    print("marks =", marks)

getMarks(students, "Priya")
