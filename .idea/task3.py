nums = [5, 12, 7, 18, 20]

filtered = filter(lambda x: x > 10, nums)
squared = map(lambda x: x * x, filtered)
result = list(squared)

print(result)

result_short = list(map(lambda x: x * x, filter(lambda x: x > 10, nums)))
print(result_short)