workshops = ("Game Design", "AI Chatbots", "Robotics") ## Titles in tuples

registrations = { ### Current registerations
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set() ## Checkin Set

def view_workshop():
    for i in range(len(workshops)):
        print(f"{i + 1}.{workshops[i]}")
    print()

def look_up(name):
    
    if name in registrations:
        return "WorkShop: " + registrations[name]
    else:
        return "Student not found"

def check_in(student):
    if student not in registrations:
        print("Student not found")
    
    elif student in checked_in:
        print("Student already checked in!")
    
    else:
        print(f"Added {student}")
        checked_in.add(student)

def view_attendance():
    regists = len(registrations)
    checked = len(checked_in)
    set_regi = set(registrations)
    left_over = set_regi - checked_in
    
    print(f"Registered students:{regists}")
    print(f"Checked in: {checked}")
    
    
    if(left_over == 0):
        print( "Everyone is here")
    else:
        print(f"Still waiting for:")
        for name in left_over:
            print(f"-{name}")

def remove_one(remove):
    if checked_in == "":
        return "there are no check-ins to remove"
    
    elif remove not in checked_in:
        return "Name does not exist"
    
    removed_name = checked_in.pop()
    return f"Removed: {removed_name}"

def clear_all(confirm):
    while(confirm != "yes" or confirm != "no"):
        confirm = input("Choice: ")
        if confirm == "yes":
            checked_in.clear()
            return "Reset completed"
        
        elif confirm == "no":
            return "Reset cancled"
        
        else:
            print("error")

def regi_newStudent(name):
    if name in registrations:
        return "Sorry they are already in"
    
    x,y,z = workshops
    print(f"1.{x} 2.{y} 3.{z}")
    
    choice = 0
    while(choice != 1 or choice != 2 or choice != 3):
        choice = int(input("Choose a selection"))
        if(choice == 1 or choice == 2 or choice == 3):
            registrations[name] = workshops[choice - 1]
            return f"{name} is registered for {workshops[choice - 1]}"
        print("Pardon me?")

def change_workshop(student):
    
    if student in registrations:
        print(f"{student}: {registrations[student]} ")
        x,y,z = workshops
        print(f"1.{x} 2.{y} 3.{z}")
        
        choice = 0
        while(choice != 1 or choice != 2 or choice != 3):
                choice = int(input("Choose a selection"))
                if(choice == 1 or choice == 2 or choice == 3):
                    registrations[student] = workshops[choice - 1]
                    return f"{student} changed to {workshops[choice - 1]}"
                print("Pardon me?")
    else:
        return "Student not found!"

def view_checkIns(choice):
    if choice == 1:
        choice = "Game Design"
    
    elif choice == 2:
        choice = "AI Chatbots"
    
    elif choice == 3:
        choice == "Robotics"
    
    else:
        return "Sorry thats not a workshop"
    
    set(choice)
    names = checked_in.intersection(choice)
    for i in registrations:
        if i in checked_in:
            names.add(i)
    if names == "":
        print("Nobody checked in")
    print(f"{choice}")
    print(names)
    
    

        


    
        

choice = 0
while(choice != 10):
    print("1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Students Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")
    
    choice = int(input("Enter your choice: "))
    print()
    
    if(choice == 1):
        view_workshop()
        
    
    elif(choice == 2):
        print()
        name = input("Enter name: ").lower()
        name = name.strip()
        print(look_up(name))
    
    elif(choice == 3):
        student = input("Enter Name: ").lower()
        student = student.strip()
        check_in(student)
    
    elif(choice == 4):
        view_attendance()
    
    elif(choice == 5):
        remove = input("Remove Who?: ")
        print(remove_one(remove))
    
    elif(choice == 6):
        confirm = input("Clear?: ").strip()
        confirm = confirm.lower()
        print(clear_all(confirm))
    
    elif(choice == 7):
        name = input("Enter name: ")
        print(regi_newStudent(name))
    
    elif(choice == 8):
        student = input("Name: ")
        print(change_workshop(student))
    
    elif(choice == 9):
        print("1.Game Design, 2. Robotics, 3. AI CHATBOT")
        choice = int(input("View Check-ins: "))
        view_checkIns(choice)
    
    elif(choice == 10):
        print("GoodBye")
    else:
        print("That wasnt an option")

        
