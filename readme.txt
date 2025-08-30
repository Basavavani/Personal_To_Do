===============================
Personal To-Do List Application
===============================

This is a simple **Command Line Interface (CLI)** based To-Do List application 
written in Python. It allows you to add, view, complete, and delete tasks. 
All tasks are saved to a file (tasks.txt) so they are available the next time 
you run the program.

-----------------
Features
-----------------
1. Add a new task (title, description, category)
2. View all tasks with status (Pending / Completed)
3. Mark tasks as completed
4. Delete tasks
5. Save tasks on exit

-----------------
Requirements
-----------------
- Python 3.x

No external libraries are required. 

-----------------
How to Run
-----------------
1. Clone or download this repository
2. Open a terminal or command prompt in the project folder
3. Run the program:
   python app.py

-----------------
Usage Example
-----------------
When you run the program, you will see:

--- Personal To-Do List ---
1. Add Task
2. View Tasks
3. Mark Task Completed
4. Delete Task
5. Exit

Choose an option by entering the number.

Example:
1. Add Task
   Enter title: Homework
   Enter description: Math exercises
   Enter category: School

2. View Tasks
   1. Homework - Math exercises [School] (Pending)

3. Mark Task Completed
   Enter task number: 1
   Task marked as Completed.

4. Delete Task
   Enter task number: 1
   Task deleted.

5. Exit
   Saves tasks to tasks.txt and exits the program.

-----------------
File Storage
-----------------
- All tasks are stored in "tasks.txt" in the same folder.
- Format: title|description|category|status
  (status = 1 if completed, 0 if pending)

-----------------
Author
-----------------
CLI To-Do Application Project
