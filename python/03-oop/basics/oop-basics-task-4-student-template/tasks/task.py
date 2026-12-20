from collections import deque

class HistoryDict:
    def __init__(self, initial_data=None):
        self._data = dict(initial_data) if initial_data else {}
        self._history = deque(maxlen=5)

    def set_value(self, key, value):
        """Set a key-value pair and record the key in history."""
        self._data[key] = value
        self._history.append(key)

    def get_value(self, key):
        """Return the value for the given key (like dict.get)."""
        return self._data.get(key)

    def get_history(self):
        """Return the list of the last 5 changed keys."""
        return list(self._history)

