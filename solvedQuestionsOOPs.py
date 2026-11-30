# 1. Create a class named as Dog 
class Dog:
    def __init__(self,name,breed):
        self.name = name
        self.breed = breed

    def GetDogInfo(self):
        print(f'\nThe Dogs name is {self.name} and it is of breed {self.breed}')

dog_1 = Dog("Snowy","Husky")
dog_1.GetDogInfo()      

dog_2 = Dog("Bull","Bull Dog")
dog_2.GetDogInfo()      


dog_3 = Dog("Dustin","German Shepherd")
dog_3.GetDogInfo()      


dog_4 = Dog("Raju","Stray")
dog_4.GetDogInfo()      


dog_5 = Dog("Nasty","Chiwawa")
dog_5.GetDogInfo()      


    
print()
print()
# 2. Create a class Car . Initialize its attributes - name, brand, color, year 
#       Print all details and if year is less than 2000 print “ {car name } should go in scrap 


class Car:
    def __init__(self,model,brand,color,year):
        self.model=model
        self.brand = brand
        self.color  = color
        self.year = year

    def GetInfo(self):

        print(f'Your Model Name is: {self.model} and is of {self.brand} brand of {self.year}, it is of {self.color} color' )


        if self.year <=2000:
            print("Your Car is nor more under maintainable condition. It needs to go to the ScrapYard")
        else:
            print("Your car is in perfect quality ccondition")

        print()

car_1 = Car("G68","Mercedes","Black",2007)
car_1.GetInfo()

car_2 = Car("Cybertruck","Tesla","Silver",1998)
car_2.GetInfo()