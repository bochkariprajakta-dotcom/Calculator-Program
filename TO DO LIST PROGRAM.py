#TO DO LIST

tasks=[]

while True:
    print("\nTO DO LIST")
    print("1.Add Task")
    print("2.View Task")
    print("3.Remove Task")
    print("4.Exit")

    choice=input("Enter Choice:")
    if choice=='1':
        task=input("Enter task:")
        tasks.append(task)
        print("Task Added!")
    elif choice=='2':
        print("\n Your Task:")
        for i, task in enumerate(tasks,stsrt=1):
            print(i,task)
    elif choice=='3':
        task_num=int(input("Enter task number to remove:"))
        if 0<task_num<=len(tasks):
            removed=tasks.pop(task_num-1)
            print(removed,"removed")
        else:
            print("Invalid task number")
    elif choice=='4':
        print("Exiting...")
        break
    else:
        print("Invalid Choice")
