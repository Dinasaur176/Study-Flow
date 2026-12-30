tasks=[]
completed_tasks=[]

while True:
    print()
    print("===============")
    print("Study Flow")
    print("The Task Manager")
    print("===============")

    print("1. Add Tasks")
    print("2. Delete Tasks")
    print("3. View All Tasks")
    print("4. Complete a Task")
    print("5. View Completed Tasks")
    print("6. Edit Completed Tasks")
    print("7. Search For a Task")
    print("8. Exit")
    choice=int(input("Enter your choice: "))

    if choice==1:
        tasks.append(input("Enter the task to add: "))
        print('Task added successfully.')
    elif choice==2:
        delete_tasks=input("Enter the task to delete: ")
        if delete_tasks in tasks:
            tasks.remove(delete_tasks)
            print('Task deleted successfully.')
        else:
            print('Task not found.')
    elif choice==3:
        print(tasks)
    elif choice==4:
        print(tasks)
        tasks_to_delete=input("Enter the task to complete: ")
        if tasks_to_delete in tasks:
            completed_tasks.append(tasks_to_delete)
            tasks.remove(tasks_to_delete)
            print("Task has been marked as completed.")
        else:
            print('Task not found.')
    elif choice==5:
        print(completed_tasks)
    elif choice==6:
        print(completed_tasks)
        completed_tasks_to_edit=input("Enter the completed task to edit: ")
        if completed_tasks_to_edit in completed_tasks:
            completed_tasks.remove(completed_tasks_to_edit)
            tasks.append(completed_tasks_to_edit)
            print('Completed task edited successfully.')
        else:
            print('Completed task not found.')
    elif choice==7:
        search_task=input("Enter the task to search for: ")
        if search_task in tasks:
            print("Task Found:" + search_task + " in tasks")
        elif search_task in completed_tasks:
            print("Task Found:" + search_task + " in completed tasks")
        else:
            print('Task not found.')
    elif choice==8:
        print("=================================")
        print("Exiting the Program....")
        print("Thanks You For Visiting Study Flow")
        print("Have a Wonderful Day!.....")
        print("==================================")
        break
