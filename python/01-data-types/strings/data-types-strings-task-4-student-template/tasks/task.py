def check_str(s: str) -> bool:

    s = s.lower()

    cleaned = "".join(ch for ch in s if ch.isalnum())

    n = len(cleaned)
    for i in range(n // 2):
        if cleaned[i] != cleaned[n - 1 - i]:
            return False
    return True