def find_max(*numbers):
    if len(numbers) == 0:
        return None

    max_number = numbers[0]

    for num in numbers:
        if num > max_number:
            max_number = num

    return max_number

result = find_max(3, 7, 2, 10)
print(result)