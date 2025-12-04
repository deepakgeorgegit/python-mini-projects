students = []

def add_student(name,age,grade):
    if not students:
        new_id = 1
    else:
        new_id = students[-1]["id"] + 1
        
    for student in students:
        student_info = { "name" : name ,
                         "age" : age,
                         "grade" : grade,
                         "id" : new_id
                         }
        students.append(student_info)
    return student_info
        
def view_students():   
    return students

def find_student(name):
    for student in students:
        if student["name"] == name:
            return student
    return None

def update_student ( id, new_name = None , new_age = None , new_grade = None):
    for student in students:
        if student["id"] == id:
            if new_name is not None:
                student["name"] = new_name
            if new_age is not None:
                student["age"] = int(new_age)
            if new_grade is not None:
                student["grade"] = new_grade
            return True
        
    return False   

def remove_student(id):
    for student in students:
        if student["id"] == id:
            students.remove(student)
            return True
    return False   

def get_name(student):
    return student["name"]

def sort_by_name():
    return sorted(students , key = get_name)

def get_age(student):
    return student["age"]

def sort_by_age():
    return sorted(students,key = get_age)


def menu():

    while True:

        print("1. Add student")
        print("2. View student")
        print("3. Find student")
        print("4. Update student")
        print("5. Remove student")
        print("6. Sort by name")
        print("7. Sort by age")
        print("8. Exit")

        choice = input("Type the choice: ")

        if choice == "8":
            print("Goodbye ! ")
            break

        elif choice == "1":
            name = input("type name")
            age = input("type age")
            grade = input("type grade")
            added = add_student(name,age,grade)
            print(added)

        elif choice == "2":
            view = view_students()
            print(view)
            

        elif choice == "3":
            name = input("type name")
            found = find_student(name)
            print(found)


        elif choice == "4":
            id_input = input("Type id no.")
            student_id = int(id_input)

            new_name = input("type new name or Press enter to skip")
            new_age = int(input("type new age or Press enter to skip"))
            new_grade = input("type new grade or Press enter to skip")

            if new_name == "":         
                 new_name = None

            if new_age == "":               
                 new_age = None

            if new_grade == "":                
                 new_grade = None
            updated = update_student(student_id,new_name,new_age,new_grade)
            print(updated)

        elif choice == "5":
            input_id = input("type your id")
            student_id = int(input_id)
            removed = remove_student(student_id)
            print(removed)

        elif choice == "6":
            sorted_list = sorted_by_name()
            print(sorted_list)

        elif choice == "7":
            sorted_list = sorted_by_age()
            print(sort_list)    
            
