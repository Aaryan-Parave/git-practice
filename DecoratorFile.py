def changecase(func):
    def wrapper():
        return func().upper()
    return wrapper

@changecase
def greet():
    return "Hello World"

@changecase
def othergreet():
    return "Bye"

print(greet())
print(othergreet())