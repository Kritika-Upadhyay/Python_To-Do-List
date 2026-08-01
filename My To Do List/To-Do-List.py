def To_Do_List():
    print("="*30)
    print(" "*7, "MY TO DO LIST")
    print("="*30)

    task = [] # Empty List.
    print("1. Enter New Task \n2. View Task \n3. Edit Task \n4. Delete Task \n5. Exit")
    choice = int(input("Enter your choice: "))

    if(choice == 1):
        no_task = int(input("Enter how many task you want to add: "))

        for i in range(1, no_task + 1):
            new_task = input(f"Enter the {i} task: ")
            task.append(new_task)

            # It's recommended to create a file named "To-Do_List.txt" for the program to work efficiently.
            with open("To-Do_List.txt", "w") as f:
                for t in task:
                 f.write(t + "\n")

            with open("To-Do_List.txt") as f:
                      r = f.read()
                      print(r)

        print("Tasks Added Successfully!")


    elif(choice == 2):
       with open("To-Do_List.txt") as f:
          r = f.read()
          print(r)


    elif(choice == 3):
        with open("To-Do_List.txt") as f:
            r = f.read() 

        d = input("Enter the task you want to delete: ")
        n = input("Enter the new task: ")

        if(d.lower() in r.lower()):
            l = r.lower()
            replaced = l.replace(d, n)

            with open("To-Do_List.txt", "w") as f:
                f.write(replaced)

            print("Task Updated Successfully!")

        else:
            print("Task not found.")

    elif(choice == 4):
        with open("To-Do_List.txt") as f:
                r = f.read() 
        
        d = input("Enter the task you want to delete: ")
        
        if(d.lower() in r.lower()):
            l = r.lower()
            remove = l.replace(d, "")
        
            with open("To-Do_List.txt", "w") as f:
                f.write(remove)
        
            print("Task Deleted Successfully!")
        
        else:
            print("Task not found.")

    elif(choice == 5):
        print("Exiting the Program...")
        return False

    else:
        print("Invalid Choice!!")

    return True

while True:
    if To_Do_List() == False:
        break