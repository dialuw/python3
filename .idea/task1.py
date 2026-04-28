def analyze_number(n):
    if n % 2 == 0:
        even_odd = "Even"
    else:
        even_odd = "Odd"

    if n > 0:
        sign = "Positive"
    elif n < 0:
        sign = "Negative"
    else:
        sign = "Zero"

    square = n * n

    return (even_odd, sign, square)

result = analyze_number(5)
print(result)