from typing import Dict

def get_dict(s: str) -> Dict[str, int]:

    s = s.lower()
    freq: Dict[str, int] = {}

    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    return freq
