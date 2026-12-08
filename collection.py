students =[]
departments = set()
subjects = ("English","Maths","Tamil")

def add_student():
    
    name = input("Enter student name:")
    age = int(input("Enter age:"))
    department = input("Enter dept: ")
    student = {
        "name" : name,
        "age" : age,
        "department" : department
    }
    students.append(student)
    departments.add(department)
    
def student_display():
    
    if not students:
        print("No student detials")
        return
    for student in students:
        print("Student detials")
        for key, value in student.items():
            print(key, ":", value)
        
def student_search():
    
    name = input("Enter student Name: ")
    for student in students:
        if student["name"].lower() == name.lower():
            print("Student found")
            print(student)
            return
    print("Student not found")
def main():
    
    while True:
        print("1-add student")
        print("2-search student")
        print("3-display-students")
        
        choice = input("Enter the choice: ")
        
        if choice == "1":
            add_student()
            
        elif choice == "2":
            student_search()
            
        elif choice == "3":
            student_display()
            
        else:
            print("thank you")
            break
        
if __name__ == "__main__":
    main()