class Scheduler:
    def __init__(self):
        self.tasks = []

    def schedule_task(self, task):
        self.tasks.append(task)

    def run_tasks(self):
        for task in self.tasks:
            task()  # Assuming task is a callable
        self.tasks.clear()  # Clear tasks after running them