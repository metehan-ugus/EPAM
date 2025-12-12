from typing import List, Tuple

def sort_unique_elements(str_list: Tuple[str, ...]) -> List[str]:
    unique_words = set(str_list)

    sorted_words = sorted(unique_words)

    return sorted_words
