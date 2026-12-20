def test_up_to_15(task):
    assert task.get_fizzbuzz_list(15) == [
        1, 2, 'Fizz', 4, 'Buzz', 'Fizz', 7, 8, 'Fizz', 'Buzz', 11, 'Fizz', 13, 14, 'FizzBuzz',
    ]


def test_one(task):
    assert task.get_fizzbuzz_list(1) == [1]


def test_length_and_multiples_of_15(task):
    result = task.get_fizzbuzz_list(45)
    assert len(result) == 45
    assert result[29] == 'FizzBuzz'
    assert result[44] == 'FizzBuzz'
