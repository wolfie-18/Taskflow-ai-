from agents.planner import generate_plan
from agents.executor import execute_steps
from agents.reviewer import review
from utils import save_to_memory

task = input("Enter task: ")

plan = generate_plan(task)

steps = plan["steps"]

print("\nGenerated Steps:")
print(steps)

results = execute_steps(steps)

print("\nExecution Results:")
for result in results:
    print(result)

review_result = review(results)

print("\nReview:")
print(review_result)

save_to_memory(task, steps)

print("\nWorkflow saved to memory")