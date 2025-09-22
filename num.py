# import numpy as np 
# arr = np.array ([[1,2,3],
#                 [4,2,5]])
# print("Array is of type :",type(arr))
# print(" NO of diamension:",arr.ndim)
# print("shape of array :",arr.shape)
# print("Size of array :",arr.size)
# print("Array store elemrnt of type :",arr.dtype)

# import numpy as np
# a= np.array ([[1,2],
#              [2,4]])
# b= np.array ([[4,2],
#              [2,1]])
# print("Array sum \n,a+b")


# import json
# import os

# # File to store tasks
# TASKS_FILE = "tasks.json"

# def load_tasks():
#     if os.path.exists(TASKS_FILE):
#         with open(TASKS_FILE, "r") as file:
#             return json.load(file)
#     return []

# def save_tasks(tasks):
#     with open(TASKS_FILE, "w") as file:
#         json.dump(tasks, file, indent=4)

# def add_task(tasks, description):
#     task = {"description": description, "completed": False}
#     tasks.append(task)
#     save_tasks(tasks)

# def view_tasks(tasks):
#     for idx, task in enumerate(tasks):
#         status = "Done" if task["completed"] else "Pending"
#         print(f"{idx+1}. {task['description']} - {status}")

# def update_task(tasks, index):
#     tasks[index]["completed"] = True
#     save_tasks(tasks)

# def delete_task(tasks, index):
#     tasks.pop(index)
#     save_tasks(tasks)

# def main():
#     tasks = load_tasks()

#     while True:
#         print("\nTo-Do List:")
#         print("1. Add Task")
#         print("2. View Tasks")
#         print("3. Update Task")
#         print("4. Delete Task")
#         print("5. Exit")

#         choice = input("Enter choice: ")

#         if choice == "1":
#             description = input("Enter task description: ")
#             add_task(tasks, description)
#         elif choice == "2":
#             view_tasks(tasks)
#         elif choice == "3":
#             index = int(input("Enter task number to mark as completed: ")) - 1
#             update_task(tasks, index)
#         elif choice == "4":
#             index = int(input("Enter task number to delete: ")) - 1
#             delete_task(tasks, index)
#         elif choice == "5":
#             print("Exiting...")
#             break
#         else:
#             print("Invalid choice. Try again.")

# if __name__ == "__main__":
#     main()




