OT = input('Введите открытый текст: ')
OT = OT + ' ' * (-len(OT) % 17)
CT = ''

for i in range(len(OT)):
    n = i % 17
    c = (n * 6 + 7) % 17
    CT = CT + OT[i - n + c]

print('Шифртекст:', CT)

CT = input('Введите шифртекст: ')
CT = CT + ' ' * (-len(CT) % 17)
OT = ''

for i in range(len(CT)):
    n = i % 17
    c = (n - 7) * 3 % 17
    OT = OT + CT[i - n + c]

print('Расшифровка:', OT)
