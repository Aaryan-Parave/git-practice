# class Student:
#     def __init__(self, name, roll_number, marks):
#         self.name = name
#         self.roll_number = roll_number
#         self.marks = marks

#     def display(self):
#         print("++++++++++++++++++++")
#         print("Name: ",self.name)
#         print("roll number: ", self.roll_number)
#         print("marks: ", self.marks)

# class StudentManagementSystem:
#     def __init__(self):
#         self.studentList = []

#     def add_student(self, name, roll_no, marks):
#         student = Student(name, roll_no, marks)
#         self.studentList.append(student)
#         return True

#     def display_students(self):
#         for student in self.studentList:
#             student.display()

#     def find_student(self, roll_no):
#         for student in self.studentList:
#             print("student.roll_no - ", roll_no)
#             if student.roll_number == roll_no:
#                 return student
#         return None


# def main():
#     system = StudentManagementSystem()
#     system.add_student("ABC", 101, 98)
#     system.add_student("xyz", 102, 64)
#     system.add_student("ABC", 103, 84)
    
#     system.find_student(101)

# if __name__ == "__main__":
#     main()



class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print()


class StudentManagementSystem:
    def __init__(self):
        self.studentlist = []

    def add_student(self, roll_no, name, marks):
        student = Student(roll_no, name, marks)
        self.studentlist.append(student)
        print("Student added successfully!")

    def display_students(self):
        if not self.studentlist:
            print("No student record found")
            return

        for student in self.studentlist:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentlist:
            if student.roll_no == roll_no:
                return student

        return None

    def delete_student(self, roll_no):
        for student in self.studentlist:
            if student.roll_no == roll_no:
                self.studentlist.remove(student)
                print("Student deleted successfully!")
                return

        print("Student not found!")


def main():
    system = StudentManagementSystem()
    try:
        while True:
            print("\n===== Student Management System =====")
            print("1. Add Student")
            print("2. Find Student")
            print("3. Delete Student")
            print("4. Display All Students")
            print("5. Exit")

            choice = int(input("Enter your choice: "))
            print()
            
            if choice == 1:
                roll_no = int(input("Enter roll number: "))
                name = input("Enter student name: ")
                marks = int(input("Enter marks: "))

                system.add_student(roll_no, name, marks)

            elif choice == 2:
                roll_no = int(input("Enter roll number to find: "))

                student = system.find_student(roll_no)

                if student:
                    student.display()
                else:
                    print("Student not found!")

            elif choice == 3:
                roll_no = int(input("Enter roll number to delete: "))

                system.delete_student(roll_no)

            elif choice == 4:
                system.display_students()

            elif choice == 5:
                print("Exiting program...")
                break

            else:
                print("Invalid choice!")
    except ValueError:
        print("Value Error: You have GIvenn the Wrong Value, Exiting")
    except Exception as e:
        print("Unexpected Exception Occured:", e)

if __name__ == "__main__":
    main()