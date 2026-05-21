number = int(input("Введіть число: "))

print(f"Таблиця множення для числа {number}:")

for i in range(1, 11):
    result = number * i
    print(f"{number} x {i} = {result}")

print("\nПовна таблиця множення:")

for i in range(1, 11):
    for j in range(1, 11):
        result = i * j
        print(f"{result:4}", end="")
    print()