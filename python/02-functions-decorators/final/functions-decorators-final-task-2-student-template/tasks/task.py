from typing import List

def split_by_index(s: str, indexes: List[int]) -> List[str]:
    length = len(s)
    valid_indices = sorted(
        set(i for i in indexes if 0 < i < length)
    )

    if not valid_indices:
        return [s]

    result = []
    start = 0
    for idx in valid_indices:
        result.append(s[start:idx])
        start = idx
    result.append(s[start:])

    return result
