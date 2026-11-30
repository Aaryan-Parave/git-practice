# create a student dictionary to store a student's details:
student = {
    "Name": "Rahul",
	"Age": 20,
	"Branch": "Computer Engineering"
}
print(student)
print("The Age of the Student is: ", student["Age"])


# Create a dictionary named products with the following data:
products = {
    'Laptop': 50000,
	'Mouse': 500,
	'Keyboard': 1000
}
print("The price of the mouse is: ",products["Mouse"])
products["Keyboard"] = 1200
print("The price of the Keyboard is", products["Keyboard"])


# 3.Write a function calculate_grade() that accepts marks and returns:
def calculate_grade(marks):
    if marks > 0 and marks <101:
        if marks >= 90:
            print("Excellent you Got A Grade with marks: ", marks)
        elif marks >= 75:
            print("Good you Got B Grade with marks: ", marks)
        elif marks >= 50:
            print("you Got C Grade with marks: ", marks)
        elif marks < 50:
            print("Sorry, Minimum required marks are 50. You failed!! ")
    else:
        print("Enter valid marks!!")

marks = int(input("Enter marks to find Grade: "))
calculate_grade(marks)


# 4. Write a function reverse_number() that accepts an integer and returns the reversed number.
def reverse_number(num):
    rev_num = 0
    while True:
        if (num == 0):
            break
        else:
            digit = num % 10
            num = num // 10
            rev_num = rev_num *10 + digit
    return rev_num

number = int(input("Enter the number to reverse: "))
reverse_num = reverse_number(number)

print("The Reversed number is: ", reverse_num)