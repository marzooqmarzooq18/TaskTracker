# tracker.py
tasks = []

def add_task(task):
    tasks.append({"text": task, "done": False})
    print(f"Task added: {task}")

def view_tasks():
    for i, t in enumerate(tasks, start=1):
        status = "✔" if t["done"] else "✗"
        print(f"{i}. [{status}] {t['text']}")

def delete_task(index):
    if 0 < index <= len(tasks):
        removed = tasks.pop(index - 1)
        print(f"Deleted: {removed}")
    else:
        print("Invalid task index")

def mark_task_complete(index):
    if 0 < index <= len(tasks):
        print(f"Task completed: {tasks[index - 1]}")
    else:
        print("Invalid task index")



if __name__ == "__main__":
    add_task("Finish Git practice")
    view_tasks()
