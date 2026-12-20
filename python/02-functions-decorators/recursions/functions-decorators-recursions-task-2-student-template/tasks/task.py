from typing import Any, List

def linear_seq(sequence: List[Any]) -> List[Any]:
    """
    Recursively flatten a nested list/tuple structure into a single list.
    """
    result: List[Any] = []
    for elem in sequence:
        if isinstance(elem, (list, tuple)):
            result.extend(linear_seq(elem))  # içini açarak ekle
        else:
            result.append(elem)
    return result
