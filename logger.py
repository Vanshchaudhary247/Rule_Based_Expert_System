class Logger:

    def __init__(self):
        self.logs = []

    def add_log(self, message):
        self.logs.append(message)

    def show_logs(self):

        print("\nReasoning Path:")

        for log in self.logs:
            print(log)