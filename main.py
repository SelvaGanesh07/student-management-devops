students=[]
while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")
    choice=input("Enter your choice: ")
    if choice=="1":
        name=input("Enter your name: ")
        students.append(name)
        print("Student added successfully")
    elif choice=="2":
        for student in students:
            print(student)
    elif choice=='3':
        print("Thank You")
        break
    else:
        print("Invalid Choice")
        
