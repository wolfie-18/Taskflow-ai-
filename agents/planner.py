def generate_plan(task):

    task = task.lower()

    if "login" in task:
        steps = [
            "Set up Flask project",
            "Create app.py",
            "Create login route",
            "Build HTML login form",
            "Add authentication logic",
            "Run Flask server"
        ]
    elif "api" in task:
        steps = [
            "Design API structure",
            "Create Flask routes",
            "Add request handling",
            "Test endpoints"
        ]
    else:
        steps = [
            f"Understand task: {task}",
            "Break into smaller modules",
            "Implement core logic",
            "Test and debug"
        ]

    return {"steps": steps}