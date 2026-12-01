import math

# class shape:
#     def cal_area():
#         print("This is the area funstion!")
#     def cal_peri():
#         print("This is the perimeter function")

# class circle(shape):

#     def __init__(self, r):
#         self.r = r

#     def cal_area(self):
#         return math.pi * (self.r **2)

#     def cal_peri(self):
#         return 2 * math.pi * self.r


# c0 = shape

# radius = int(input("Enter the radius: "))

# c1 = circle(radius)
# c1_area = c1.cal_area()
# c1_peri = c1.cal_peri()

# c0.cal_area()
# print(f"The area of the circle with radius {radius} is {c1.cal_area():.2f}")
# c0.cal_peri()
# print(f"The perimeter of the circle with radius {radius} is {c1.cal_peri():.2f}")

# class Animal:
#     def __init__(self, name, legs):
#         self.name = name
#         self.legs = legs

#     def getName():
#         print("This function gives the name of the Animal!")

#     def getNoOfLegs():
#         print("This function will give the number of Legs!")


# class Dog(Animal):
#     def getName(self):
#         print("This is ",self.name)
#     def getNoofLegs(self):
#         print(f"and have {self.legs}")


# a1 = Dog("Puppy", 4)
# a1.getName()
# a1.getNoofLegs()

# class company:
#     def getCompanyname(self):
#         print("Parent class")
#         return "Google"

# class employee(company):
#         def info(self):
#              c_name = self.getCompanyname()
#              print("The Employee is in ", c_name)

# emp = employee()
# emp.info()
# emp.getCompanyname()

## multi level inheritence

# class vehicle:
#     def getVehicle(self):
#         print("This is parent class of Vehicle")

# class car(vehicle):
#     def getCar(self):
#         print("This is a vehicle class")

# class truck(vehicle):
#     def gettruck():
#         print("This is a truck")

# class SuperCar(car, vehicle):
#     def getSuperCar(self):
#         print("This is Super car ")
              
# Scar = SuperCar()
# truck = truck

# Scar.getSuperCar()
# truck.gettruck()
# Scar.getCar()
# Scar.getVehicle()

#another example of multiple inheritance
# class family:
#     def family_info(self):
#         print("This is family")

# class father(family):
#     def father_info(self):
#         print("Father: Who broke the pot")

# class mother(family):
#     def mother_info(self):
#         print("Mother: The Cat")

# class son(father, mother):
#     def son_info(self):
#         print("Son: hello")

# s = son()
# s.family_info()
# print()
# s.son_info()
# s.father_info()
# s.mother_info()


# class company:
#     def Company_info(name, location):
#         print("This is ", name)
#         print("and in ", location)

# class person:
#     def parsonInfo( name, age):
#         print("This is ",name," of age ", age)
        

# class Employee(company, person):
#     def Employee_Info(salary, skill):
#         print("This Employee have salary ", salary)
#         print("With the Skills of ", skill)

# emp = Employee

# emp.parsonInfo("Dr.Doom", 99)
# emp.Employee_Info(0, "Madness")
# emp.Company_info("Latveria", "Earth")

