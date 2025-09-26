# попросить пользователя 11 раз ввести числа.
# подсчитать кол-во положительных и отрицательных
counter_positive = 0
counter_negative = 0
for i in range(11):
    num = int(input('введите число'))
    if num > 0:
        counter_positive += 1
    if num < 0:
        counter_negative += 1

num_list = [45, 56, 77, 12, -9, -3, 0, 7]
num_tuple = [45, 56, 77, 12, -9, -3, 0, 7]
for num in num_list:
    print(num)

for num in num_tuple:
    print('элемент кортежа{n}')
