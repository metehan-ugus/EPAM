from typing import Any, Dict, List, Set

def check(lst: List[Dict[Any, Any]]) -> Set[Any]:

    unique_values: Set[Any] = set()

    for d in lst:
        for value in d.values():
            unique_values.add(value)

    return unique_values