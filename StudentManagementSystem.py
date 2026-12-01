class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def display(self):
        print("++++++++++++++++++++")
        print("Name: ",self.name)
        print("roll number: ", self.roll_number)
        print("marks: ", self.marks)

class StudentManagementSystem:
    def __init__(self):
        self.studentList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentList.append(student)
        return True

    def display_students(self):
        for student in self.studentList:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentList:
            print("student.roll_no - ", roll_no)
            if student.roll_number == roll_no:
                return student
        return None


def main():
    system = StudentManagementSystem()
    system.add_student("ABC", 101, 98)
    system.add_student("xyz", 102, 64)
    system.add_student("ABC", 103, 84)
    
    system.find_student(101)

if __name__ == "__main__":
    main()