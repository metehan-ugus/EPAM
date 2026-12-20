from typing import Dict

def combine_dicts(*args:Dict[str, int]) -> Dict[str, int]:
    result: Dict[str, int] = {}
    for d in args:
        for k, v in d.items():
            result[k] = result.get(k, 0) + v
    return result

