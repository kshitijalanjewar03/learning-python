# Stage 1: Basic Todo list
tasks = []
def add_task(task):
    tasks.append(task)
    print(f"Added task: {task}")
def list_tasks():
    print("Your tasks:", tasks)

if __name__ == "__main__":
    add_task("Learn python")
    list_tasks()
