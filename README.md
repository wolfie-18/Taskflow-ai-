# TaskFlow AI

TaskFlow AI is a multi-agent workflow automation system built in Python that converts natural language tasks into structured executable workflows.

## Features

* Natural Language Task Understanding
* Automatic Task Planning
* Multi-Agent Architecture
* Workflow Memory Storage
* Reusable Workflows
* Modular Python Codebase
* Environment Variable Support for API Keys

## Architecture

User Task

↓

Planner Agent

↓

Workflow Generation

↓

Executor Agent

↓

Memory Storage

↓

Output Result

## Project Structure

taskflow-ai/

├── app.py

├── requirements.txt

├── .gitignore

├── agents/

│ ├── planner.py

│ ├── executor.py

│ ├── memory.py

├── memory/

│ └── workflows.json

├── workflows/

│ └── samples/

└── README.md

## Installation

### Clone Repository

```bash
git clone https://github.com/wolfie-18/Taskflow-ai-.git
cd Taskflow-ai-
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_api_key_here
```

## Run Project

```bash
python app.py
```

Example:

```text
Enter Task:
Build a login page using Flask
```

Output:

```text
Step 1: Create Flask Application
Step 2: Create Login Route
Step 3: Design HTML Template
Step 4: Add Authentication Logic
```

## Multi-Agent Workflow

### Planner Agent

* Understands user intent
* Creates execution plan

### Executor Agent

* Executes generated workflow steps

### Memory Agent

* Stores workflows
* Retrieves previous workflows

## Tech Stack

* Python
* OpenAI API
* JSON Storage
* Environment Variables
* Multi-Agent Architecture

## Future Improvements

* Web Dashboard
* Workflow Visualization
* Database Integration
* Multi-User Support
* Voice Commands
* Autonomous Workflow Execution

## Author

Kunal Singh

Built to explore Generative AI, Agentic AI Systems, Workflow Automation, and Multi-Agent Architectures.
