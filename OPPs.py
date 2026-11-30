class person:
    dept = "IT"
    def __init__(self,name,age,id):
        self.name = name
        self.age = age
        self.id = id

    def  getId(self):
        return self.id

p1 = person("Pranav",20,13)

print(p1.name)
print(p1.age)

print(p1.getId())
print(p1.dept)