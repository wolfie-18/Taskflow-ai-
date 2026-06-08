def save_user():
    return "User saved successfully"


def send_email():
    return "Email sent successfully"


def notify_admin():
    return "Admin notified successfully"


def execute_steps(steps):

    results = []

    for step in steps:

        normalized = step.strip().lower()

        if normalized == "save user":
            results.append(save_user())

        elif normalized == "send email":
            results.append(send_email())

        elif normalized == "notify admin":
            results.append(notify_admin())

        elif "flask project" in normalized:
            results.append("Flask project set up successfully")

        elif "app.py" in normalized:
            results.append("app.py created successfully")

        elif "login route" in normalized:
            results.append("Login route created successfully")

        elif "html login form" in normalized:
            results.append("HTML login form built successfully")

        elif "authentication logic" in normalized:
            results.append("Authentication logic added successfully")

        elif "flask server" in normalized:
            results.append("Flask server started successfully")

        elif "design api structure" in normalized:
            results.append("API structure designed successfully")

        elif "flask routes" in normalized:
            results.append("Flask routes created successfully")

        elif "request handling" in normalized:
            results.append("Request handling added successfully")

        elif "test endpoints" in normalized:
            results.append("API endpoints tested successfully")

        elif "understand task" in normalized:
            results.append("Task understood successfully")

        elif "break into smaller modules" in normalized:
            results.append("Task broken into smaller modules successfully")

        elif "implement core logic" in normalized:
            results.append("Core logic implemented successfully")

        elif "test and debug" in normalized:
            results.append("Task tested and debugged successfully")

        else:
            results.append(f"Performed step: {step}")

    return results