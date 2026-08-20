import json
from collections import Counter

class TaskManager:
    def __init__(self,filename="tasks.json"):
        self.tasks = []
        self.filename = filename
        self.load_tasks()
        
    # Add Task
    def add_task(self):
        title = input("Enter task title: ").strip()

        if not title:
            print("Task Title cannot be empty.")
            return
        
        priority = input("Enter priority (High/Medium/Low): ").strip().capitalize()

        if priority not in ["High", "Medium", "Low"]:
            print("Invalid priority.")
            return
        
        task = {
            "id": self.get_next_id(),
            "title": title,
            "priority":priority,
            "status": "Pending"
        }

        self.tasks.append(task)
        self.save_tasks()
        
        print("Task added succesfully!")
        
    # generate task ID
    def get_next_id(self):
        if not self.tasks:
            return 1
        return max(task['id'] for task in self.tasks) + 1 
    
    # view Tasks
    def view_tasks(self):
        if not self.tasks:
            print("\nNo tasks found.")
            return
        
        print("\n======= TASKS ==========")
        for task in self.tasks:
            print(f"ID: {task['id']} | {task['title']} | Priority: {task['priority']} | Status: {task['status']}")
            
    # Complete Task
    def complete_task(self):
        try: 
            task_id = int(input("Enter task ID: "))
        except ValueError:
            print("Please enter a valid number: ")
            return
        
        for task in self.tasks:
            if task['id'] == task_id:
                if task['status'] == "Completed":
                    print("Task is already completed.")
                    return
                
                task["status"] = "Completed"
                self.save_tasks()
                
                print("Task Completed Successfully!")
                return
            
        print("Task not found.")
        
    # Delete task
    def delete_task(self):
        try: 
            task_id = int(input("Enter task ID: "))
        except ValueError:
            print("Please enter a valid number: ")
            return
        
        for task in self.tasks:
            if task['id'] == task_id:
                self.tasks.remove(task)
                self.save_tasks()
                
                print("Task deleted succesfully!")
                return
        print("Task not found.")

    # Search Task
    def search_task(self):
        keyword = input("Enter search keyword: ").strip().lower()
        found = False
        
        print("\n========= Search Results ==========")
        
        for task in self.tasks:
            if keyword in task['title'].lower():
                print(f"ID: {task['id']} | {task['title']} | Priority: {task['priority']} | Status: {task['status']}")
                
                found = True
                
        if not found:
            print("No matching tasks found.")
            
    # Statistics
    def statistics(self):
        total = len(self.tasks)
        
        completed = sum(1 for task in self.tasks if task['status'] == 'Completed')
        
        pending = total - completed
        
        priorities = Counter(task["priority"] for task in self.tasks)

        print("\n========== TASK STATISTICS ============")

        print(f"Total Tasks     :  {total}")
        print(f"Completed Tasks     :  {completed}")
        print(f"Pending Tasks     :  {pending}")
        
        if total > 0:
            completed_rate = (completed/total) * 100
            print(f"Completion Rate : {completed_rate:.2f}%")
            
        print("\nPriority Breakdown: ")

        for priority, count in priorities.items():
            print(f"{priority}:{count}")

            
    # Save tasks
    def save_tasks(self):
        try:
            with open(self.filename, "w") as file:
                json.dump(
                    self.tasks,
                    file,
                    indent=4
                )
        except OSError as error:
            print(f"error saving tasks: {error}")
            
    # Load Tasks
    def load_tasks(self):
        try:
            with open(self.filename, "r") as file:
                self.tasks = json.load(file)
                
        except FileNotFoundError:
            self.tasks = []
            
        except json.JSONDecodeError:
            print("Task file is corrupted.")
            self.tasks = []
        except OSError as error:
            print(f"Error loading tasks: {error}")    
            self.tasks = []
            
# Application
def main():
    manager = TaskManager()
    
    while True:
        print("\n")
        print("="*40)
        print("        CLI TASK MANAGER")
        print("="*40)
        
        print("1. Add Task")
        print("2. View Task")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Search Task")
        print("6. Task Statistics")
        print("7. Exit")
        
        print("="*40)
        
        choice = input("Enter your choice: ").strip()        

        if choice == "1":
            manager.add_task()
        elif choice == "2":
            manager.view_tasks()
        elif choice == "3":
            manager.complete_task()
        elif choice == "4":
            manager.delete_task()
        elif choice == "5":
            manager.search_task()
        elif choice == "6":
            manager.statistics()
        elif choice == "7":
            print("Thank You for using CLI Task Manager!!")
            break
        else:
            print("Invalid Choice. Plase try again....")
            
if __name__ == "__main__":
    main()
                
        
