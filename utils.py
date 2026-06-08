import json

MEMORY_FILE = "memory/memory.json"


def load_memory():
    with open(MEMORY_FILE, "r") as file:
        return json.load(file)


def save_to_memory(task, steps):
    memory = load_memory()

    memory.append({
        "task": task,
        "steps": steps
    })

    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)