from typing import List


class Counter:
    def __init__(self, values: List[int]):
        self.values = values

    def __add__(self, other: str) -> List[str]:
 
        if not isinstance(other, str):
            raise TypeError("Can only add Counter to a string")
        return [f"{v} {other}" for v in self.values]

