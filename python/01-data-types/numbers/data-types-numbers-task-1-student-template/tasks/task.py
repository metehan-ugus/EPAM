from typing import Union


NumType = Union[int, float]

def some_expression_with_rounding(a: NumType, b: NumType) -> NumType:
  value = (12 * a + 25 * b) / (1 + a ** (2 ** b))
  result = round(value, 2)
  return result
