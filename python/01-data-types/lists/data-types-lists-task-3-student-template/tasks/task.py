from typing import List

def foo(nums: List[int]) -> List[int]:
    n = len(nums)
    result = [0] * n

    zero_count = nums.count(0)

    if zero_count > 1:
        return result

    if zero_count == 0:
        total_product = 1
        for num in nums:
            total_product *= num
        for i in range(n):
            result[i] = total_product // nums[i]
        return result

    if zero_count == 1:
        total_product = 1
        zero_index = nums.index(0)
        for num in nums:
            if num != 0:
                total_product *= num
        result[zero_index] = total_product
        return result