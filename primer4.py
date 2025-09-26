n = int(input('введите кол-во дней: '))

left = 'G'
central = 'C'
right = 'V'

for i in range(n):
    # действия Маши
    right, central = central, right
    left, central = central, left
print(left + central + right)
