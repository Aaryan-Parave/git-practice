employees = {
    "emp_id": 101,
    "emp_name": "Aaryan",
    "emp_dept": "IT",
    "emp_salary": 25000,
    "emp_exp": 9   #years of experience
}

print(employees)

print("---add new key-value pair---")
employees["emp_joinDt"] = 2025
print(employees)

print("---print employees dept Name---")
print(employees["emp_dept"])

print("---print all keys---")
for key in employees.keys():
    print(key)

print("---print all values---")
for value in employees.values():
    print(value)