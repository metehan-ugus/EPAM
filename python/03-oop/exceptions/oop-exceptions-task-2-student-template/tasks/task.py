from typing import Union


def divide(str_with_ints: str) -> Union[float, str]:
    """
    Returns the result of dividing two numbers or an error message.
    :arg
        str_with_ints: str, ex. "4 2";
    :return
        result of dividing: float, ex. 2.0 (4 / 2 = 2.0);
        error response in "Error code: {error message}: str;
    """
    try:
        # split() boşluk sayısını dikkate almaz → hem tek hem çok boşluk çalışır
        a_str, b_str = str_with_ints.split()
        a, b = int(a_str), int(b_str)
        return a / b
    except Exception as e:
        return f"Error code: {e}"

