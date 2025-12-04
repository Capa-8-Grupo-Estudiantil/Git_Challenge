class Calculator:
    def __init__(self):
        self.history = []

    def add(self, a, b):
        result = a + b
        self.history.append(result)
        return result

    def subtract(self, a, b):
        result = a - b
        self.history.append(result)
        return result

<<<<<<< Updated upstream
    def divide(self, a, b):
        return a / b

    def previous_result(self):
        if self.history:
            return self.history[-1]
        return None
=======
    def previous_result(self):
        if self.history:
            return self.history[-1]
        return None
>>>>>>> Stashed changes
