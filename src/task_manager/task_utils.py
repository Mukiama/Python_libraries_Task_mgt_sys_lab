from datetime import datetime

# Import validation functions
from task_manager.validation.validation import (validate_task_title, validate_task_description, validate_due_date)


# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date): 
    clean_title = validate_task_title(title)
    clean_description = validate_task_description(description)
    clean_due_date = validate_due_date(due_date)

    task ={
        "title": clean_title,
        "description": clean_description, 
        "due_date": clean_due_date,
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    try:
        tasks[index]["completed"] =True
        print(f"Task '{tasks[index]['title']} marked as complete!")
    except IndexError: 
        print("Invalid task index")


    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = [task for task in tasks if not task["completed"]]

    if not pending_tasks:
        print("No pending tasks")
        return

    for task in pending_tasks:
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Due Date: {task['due_date']}")
        print("-" * 30)

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if not tasks:
        return 0
    completed_tasks = sum(1 for task in tasks if task["completed"])
    return (completed_tasks / len(tasks)) * 100

    print(f"{calculate_progess():..2f}%")