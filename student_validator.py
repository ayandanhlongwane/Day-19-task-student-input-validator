def get_student_name():
    while True:
        name = input("Enter student name: ")
        if name != "":
            return name
        else:
            print("Name cannot be empty. Try again.")
def get_student_age():
    while True:
        age_input = input("Enter student age: ")
        if age_input.isdigit():
            age = int(age_input)
            if age > 0:
                return age
            else:
                print("Age must be more than 0.")
        else:
            print("Please enter numbers only.")

students = []

print("=== Student Input Validator ===")
for i in range(3):
    print("\nEntering details for Student " + str(i+1) + ":")
    name = get_student_name()
    age = get_student_age()
    students.append({"name": name, "age": age})
print("\n=== Student Records ===")
for student in students:
    print("Student Name:", student["name"], " Age:", student["age"])
