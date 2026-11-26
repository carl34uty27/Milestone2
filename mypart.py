#A. Input validation
def ask_number(question, low, high):
    while True:
        try:
            number = int(input(question))
            if low <= number <= high:
                return number
            print(f"Please enter a number from {low} to {high}.")
        except ValueError:
            print("That is not a number. Try again.")
#B. Date checking
def is_overdue(task):
    return bool(
        task["due"]
        and not task["done"]
        and task["due"] < date.today().isoformat()
    )
#C. Displaying tasks
def show_tasks(tasks):
    for number, task in enumerate(tasks, start=1):
        show_task(number, task)
#D. Selecting a task
def choose_task(data):
    if not data["tasks"]:
        print("You have no tasks yet.")
        return None

    print("\nAll tasks:")
    show_tasks(data["tasks"])

    return data["tasks"][
        ask_number("Choose a task number: ", 1, len(data["tasks"])) - 1
    ]