numbers = [10, 20, 30, 40, 50]

def average(values):
    total = 0
    for n in values:
        total = total + n
    result = total /  len(values)
    return result

print("Сумма:", sum(numbers))
print("Среднее значение:", average(numbers))
