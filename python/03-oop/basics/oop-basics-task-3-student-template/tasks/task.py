class Counter:
    def __init__(self, start: int = 0, stop: int = None):
        self.value = start
        self.stop = stop

    def increment(self):
        """Increase counter by 1 if stop not reached, else print warning."""
        if self.stop is not None and self.value >= self.stop:
            print("Maximal value is reached.")
        else:
            self.value += 1

    def get(self) -> int:
        """Return the current counter value."""
        return self.value
