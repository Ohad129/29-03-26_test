def find_median(numbers: list) -> float:
    """
    the function receives a list and returns the median
    :param numbers:
    :return: median of list
    """
    numbers.sort()
    if len(numbers) == 1:
        return float(numbers[0])
    if len(numbers) % 2 == 1:
        return float(numbers[int(len(numbers) / 2)])
    _sum = numbers[int(len(numbers) / 2)] + numbers[int(len(numbers) / 2 - 1)]
    return _sum / 2

numbers = [3, 1, 4, 1, 5]
print(find_median(numbers))
numbers = [7, 2, 10, 9]
print(find_median(numbers))
numbers = [42]
print(find_median(numbers))