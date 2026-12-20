from typing import List, Tuple, Union

def seq_sum(sequence: Union[List, Tuple]) -> int:

    total = 0
    for elem in sequence:
        if isinstance(elem, (list, tuple)):
            total += seq_sum(elem)
        else:
            total += elem
    return total