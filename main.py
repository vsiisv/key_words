def max_number(a, b):
    if a > b:
        return a
    else:
        return b

def empty_function():
    pass

def even_numbers(n):
    for number in range(2, n + 1):
        if number % 2 == 0:
            yield number

for num in  even_numbers(10):
    print(num)

def test_mux_number():
    assert max_number(4, 9) == 9, "Ошибка: max_number(4, 9) должен вернуть 9"
    assert max_number(-3, -99) == -3, "Ошибка: max_number(-3, -99) должен вернуть -3"
    assert max_number(4, 4) == 4, "max_number(4, 4) должен вернуть 4"

max_value = max_number(4, 9)
print(max_value)
max_value = max_number(-4, -99)
print(max_value)
max_value = max_number(4, 4)
print(max_value)

test_mux_number()
print("Все тесты пройдены!")