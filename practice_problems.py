"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""

def has_duplicates(product_ids):
    seen = set()
    for pid in product_ids:
        if pid in seen:
            return True
        seen.add(pid)
    return False

while True:
    user_input = input("Enter product IDs separated by spaces (or type 'exit' to quit): ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    try:
        product_ids = [int(x) for x in user_input.split()]
        print(has_duplicates(product_ids))
    except ValueError:
        print("Please enter only numbers separated by spaces.")

"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""
class OrderManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_oldest_task(self):
        if self.tasks:
            return self.tasks.pop(0)
        else:
            return "No tasks available"

if __name__ == "__main__":
    tq = OrderManager()
    print("\n--- Task Queue ---")
    print("Commands: 'add <task>', 'remove', 'exit'\n")

    while True:
        user_input = input("Enter command: ").strip().lower()

        if user_input == "exit":
            print("Exiting Task Manager...")
            break
        elif user_input.startswith("add "):
            task = user_input[4:].strip()
            tq.add_task(task)
            print(f"Added task: {task}")
        elif user_input == "remove":
            print("Removed:", tq.remove_oldest_task())
        else:
            print("Invalid command. Try again.")

"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:
    def __init__(self):
        self.values = set()

    def add(self, value):
        self.values.add(value)

    def get_unique_count(self):
        return len(self.values)
if __name__ == "__main__":
    tracker = UniqueTracker()
    print("\n--- Unique Value Counter ---")
    print("Type numbers to add them.")
    print("Type 'count' to see how many unique values were added.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Enter a number (or 'count'/'exit'): ").strip().lower()

        if user_input == "exit":
            print("Exiting program...")
            break
        elif user_input == "count":
            print(f"Unique values count: {tracker.get_unique_count()}")
        else:
            try:
                value = int(user_input)
                tracker.add(value)
                print(f"Added {value}")
            except ValueError:
                print("Please enter a valid number, 'count', or 'exit'.")
