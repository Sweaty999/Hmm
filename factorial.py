number = int(input("Введіть число від 0 до 10: "))

factorial = 1

if number < 0 or number > 10:
    print("Помилка! Число має бути від 0 до 10.")
else:
    print(f"Обчислення факторіала числа {number}:")

    for i in range(1, number + 1):
        factorial *= i
        print(f"Крок {i}: factorial = {factorial}")

    print(f"{number}! = {factorial}")