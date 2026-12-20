from typing import Tuple

def get_tuple(num: int) -> Tuple[int]:

    num_str = str(num)
    
    digits = [int(ch) for ch in num_str]
    
    return tuple(digits)