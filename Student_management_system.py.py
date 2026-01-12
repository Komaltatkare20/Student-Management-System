students=[]

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    

    choice = input("Enter your choice:")

    #Add Student
    if choice == "1":
        roll = int(input("Enter roll no:"))
        name = input("Enter your name:")
        marks = float(input("Enter marks:"))
        address = input("Enter address:")

        student = {
            "roll": roll,
            "name": name,
            "marks": marks,
            "address": address
            }

        students.append(student)
        print("Student added successully!")

    #View Student
    elif choice =="2":
        if len(students) == 0:
            print("No student record found.")
        else:
            print("\nRoll\tName\tMarks")
            for s in students:
                print(f"{s['roll']}\t{s['name']}\t{s['marks']}\t{s['address']}")

    #Search Student
    elif choice =="3":
        search_roll = int(input("Enter roll number to search:"))
        found = False

        for s in students:
            if s["roll"] == search_roll:
                print(f"Student Found: {s['name']} - {s['marks']} - {s['address']}")
                found = True
                break
        if not found:
            print("Student not found.")

    #Delete Student
    elif choice =="4":
        delete_roll = int(input("Enter roll number to delete:"))
        for s in students:
            if s["roll"] == delete_roll:
                students.remove(s)
                print("Student deletes successfully.")
                break
                
            
        else:
            print("Student not found.")

    #Exit
    elif choice == "5":
        print("Exiting program. Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
