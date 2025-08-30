class Task:
    def __init__(self, title, description, category):
        self.title = title
        self.description = description
        self.category = category
        self.completed = False

    def mark_completed(self):
        self.completed = True


def save_tasks(tasks):
    with open("tasks.txt", "w") as f:
        for t in tasks:
            line = t.title + "|" + t.description + "|" + t.category + "|" + ("1" if t.completed else "0") + "\n"
            f.write(line)


def load_tasks():
    tasks = []
    try:
        with open("tasks.txt", "r") as f:
            lines = f.readlines()
        for line in lines:
            parts = line.strip().split("|")
            t = Task(parts[0], parts[1], parts[2])
            if parts[3] == "1":
                t.mark_completed()
            tasks.append(t)
    except FileNotFoundError:
        pass
    return tasks


def main():
    tasks = load_tasks()
    while True:
        print("\n--- Personal To-Do List ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter title: ")
            description = input("Enter description: ")
            category = input("Enter category: ")
            tasks.append(Task(title, description, category))

        elif choice == "2":
            for i, t in enumerate(tasks, start=1):
                status = "Completed" if t.completed else "Pending"
                print(f"{i}. {t.title} - {t.description} [{t.category}] ({status})")

        elif choice == "3":
            index = int(input("Enter task number: ")) - 1
            if 0 <= index < len(tasks):
                tasks[index].mark_completed()

        elif choice == "4":
            index = int(input("Enter task number: ")) - 1
            if 0 <= index < len(tasks):
                tasks.pop(index)

        elif choice == "5":
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break


if __name__ == "__main__":
    main()
