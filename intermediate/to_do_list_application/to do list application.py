print("Welcome to the To Do List Application")
print("Hi! You can maintain a record of your daily tasks here")

def description():
    print("\n----- TO-DO LIST -----")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

description()
task_list=[]

while True:
    choice = input("\nEnter your choice: ")

    if(choice=="1"):
        task = input("\nEnter task: ")
        task_list.append(task)
        print("Task added successfully!\n")
        description()

    elif(choice=="2"):
        if(len(task_list)==0):
            print("\nNo tasks available")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(task_list):
                print(i+1,". ",task,sep="")
            description()

    elif(choice=="3"):
        if(len(task_list)==0):
            print("No tasks available to delete")
        else:
            delete_task=int(input("\nEnter task number to be deleted: "))
            if 1<=delete_task <= len(task_list):
                task_list.pop(delete_task-1)
                print("Task",delete_task, "deleted successfully!\n")
            else:
                print("Invalid task number. Please try again")
        description()

    elif(choice=="4"):
        print("Thank you for using the To-Do List Application!")
        break

    else:
        print("Invalid choice. Please try again")