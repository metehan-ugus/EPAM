def get_fractions(a_b: str, c_b: str) -> str:

    a_num, a_den = map(int, a_b.split('/'))
    b_num, b_den = map(int, c_b.split('/'))

    if a_den != b_den:
        raise ValueError("Fractions must have the same denominator!")

    sum_num = a_num + b_num
    denominator = a_den

    return f"{a_b} + {c_b} = {sum_num}/{denominator}"