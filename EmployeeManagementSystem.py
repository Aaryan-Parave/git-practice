class Employee:
    def __init__(self, emp_id, name, age, salary):
        self.emp_id = emp_id
        self.name = name
        self.age = age
        self.salary = salary
    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.emp_id)
        print("Marks:", self.age)
        print("Salary:", self.salary)
        print()

class EmplpyeeManagementSystem:
    def __init__(self):
        self.list = []
    def add_employee(self, emp_id, name, age, salary):
            emp = Employee(emp_id, name, age, salary)
            self.list.append(emp)
            print("Employee added successfully!")
    def display_employee(self):
        if not self.list:
            print("No record found")
            return

        for emp_d in self.list:
            emp_d.display()

    def find_employee(self, emp_id):
        for emp in self.list:
            if emp.emp_id == emp_id:
                return emp

        return None

    def delete_employee(self, emp_id):
        for emp in self.list:
            if emp.emp_id == emp_id:
                self.list.remove(emp)
                print("Deleted successfully!")
                return

        print("Employee not found!")

def main():
    system = EmplpyeeManagementSystem()
    try:
        while True:
            print("1. Add Employee")
            print("2. Display Employees")
            print("3. Find Employee")
            print("4. Delete Employee")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                emp_id = input("Enter employee ID: ")
                name = input("Enter employee name: ")
                age = int(input("Enter employee age: "))
                salary = float(input("Enter employee salary: "))
                system.add_employee(emp_id, name, age, salary)
            elif choice == "2":
                system.display_employee()
            elif choice == "3":
                emp_id = input("Enter employee ID to find: ")
                emp = system.find_employee(emp_id)
                if emp:
                    emp.display()
                else:
                    print("Employee not found!")
            elif choice == "4":
                emp_id = input("Enter employee ID to delete: ")
                system.delete_employee(emp_id)
            elif choice == "5":
                break
            else:
                print("Invalid choice! Please try again.")
    except ValueError:
        print("Value Error: You have given the wrong value, exiting.")
    except Exception as e:
        print("Unexpected Exception Occurred:", e)
main()