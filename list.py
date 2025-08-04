print("Hi what is your data to be updated today?")
def load_tasks():
    try:
        with open("Todo.txt", "r") as file:
            tasks = [task.strip() for task in file.readlines()]
        return tasks
    except FileNotFoundError:
        return []
    
def save_tasks(tasks):
    with open ("Todo.txt","w") as file :
        for task in tasks :
            file.write(task + "\n")
    print("💾 Tasks saved to file.")

def show_tasks(tasks):
    if not tasks :
        print("No Tasks Found!")
    else:
        print("\n Your To Do List:")
        for i,task in enumerate(tasks,start=1) :
            print(f"{i}.{task}")
        print()

def add_task(tasks):
    new_task = input("Enter a new task :").capitalize()
    tasks.append("[]" + new_task)
    print(f"✅ Task added: {new_task}")

def mark_done(tasks):
    try :
        show_tasks(tasks)       
        choice = int(input("Enter the number of the task you want to modify :"))
        if 1<= choice <= len(tasks) :
            if tasks[choice-1].startswith("[X]"):
                print("Task is already marked as done. ") 
            else:
                tasks[choice-1] = tasks[choice-1].replace("[]","[X]",1)
                print("✅ Task marked as done.")
        else:
            print("Enter a valid task number!")
    except ValueError :
        print("Enter a valid number!")

def delete_task(tasks):
    show_tasks(tasks)
    try :
        choice = int(input("Enter the number of the task you want to delete :"))
        if 1<= choice <= len(tasks) :
            removed = tasks.pop(choice-1)
            print(f"Deleted task : {removed}")
        else:
              print("Enter a valid task number!")
    except ValueError:
        print("❌ Please enter a valid number.")

def main():
        tasks = load_tasks()

        while True :
            print("\n📋 To-Do List Menu:")
            print("1. View Tasks")
            print("2. Add Task")
            print("3. Mark Task as Done")
            print("4. Delete Task")
            print("5. Exit")
        
            choice =  input("Enter your choice (1-5): ")
        
            if choice == "1":
              show_tasks(tasks)
            elif choice == "2":
              add_task(tasks)
              save_tasks(tasks)
            elif choice == "3":
              mark_done(tasks)
              save_tasks(tasks)
            elif choice == "4":
              delete_task(tasks)
              save_tasks(tasks)
            elif choice == "5":
              save_tasks(tasks)
              print("👋 Goodbye! Your tasks have been saved.")
              break
        
            else:
               print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()