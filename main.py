import threading
import time

tasks = []

def worker():
    while tasks:
        task = tasks.pop(0)

        print(f"Processing: {task}")

        time.sleep(2)

        print(f"Done: {task}")

def add_task(task):
    tasks.append(task)

add_task("Resize image")
add_task("Send email")
add_task("Generate PDF")

thread = threading.Thread(target=worker)
thread.start()
