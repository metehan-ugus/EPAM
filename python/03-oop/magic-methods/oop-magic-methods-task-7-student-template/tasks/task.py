from contextlib import ContextDecorator
from datetime import datetime


class LogFile(ContextDecorator):
    def __init__(self, filename: str):
        self.filename = filename
        self._start_time: datetime | None = None

    def __enter__(self):
        self._start_time = datetime.now()
        return self

    def __exit__(self, exc_type, exc, tb):
        end_time = datetime.now()
        run = (end_time - self._start_time) if self._start_time else None
        error_msg = "None" if exc is None else str(exc)

        line = f"Start: {self._start_time} | Run: {run} | An error occurred: {error_msg}\n"

        with open(self.filename, "a") as f:
            f.write(line)

        return False
