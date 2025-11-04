# tracker.py
tasks = []

def add_task(task):
    tasks.append({"text": task, "done": False})
    print(f"Task added: {task}")

def view_tasks():
    for i, t in enumerate(tasks, start=1):
        status = "✔" if t["done"] else "✗"
        print(f"{i}. [{status}] {t['text']}")

if __name__ == "__main__":
    add_task("Finish Git practice")
    view_tasks()
