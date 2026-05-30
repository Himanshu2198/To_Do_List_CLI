from functions import load_todos, show_todos, add_todo, complete_todo, delete_todo

def main():
    todos = load_todos()
    print("*********Todo-List App***********")
    print("Commands: add, list, done, delete, quit")

    while True:
        command = input("\n> ").strip().lower()

        if command == "list":
            show_todos(todos)

        elif command.startswith("add "):
            task = command[4:].strip()
            if task:
                add_todo(todos, task)
            else:
                print("Please provide a task name.")

        elif command.startswith("done "):
            try:
                index = int(command[5:].strip())
                complete_todo(todos, index)
            except ValueError:
                print("Please provide a valid number.")

        elif command.startswith("delete "):
            try:
                index = int(command[7:].strip())
                delete_todo(todos, index)
            except ValueError:
                print("Please provide a valid number.")

        elif command == "quit":
            print("Goodbye!")
            break

        else:
            print("Unknown command. Try: add <task>, list, done <#>, delete <#>, quit")

if __name__ == "__main__":
    main()