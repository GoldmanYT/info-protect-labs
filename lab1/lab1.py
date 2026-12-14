OT = input('Введите открытый текст: ')
V = 'АБВГДЕЁЖЗИКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
CT = ''

for i in range(len(OT)):
    n = V.index(OT[i])
    c = (n * 14 + 4) % 33
    CT = CT + V[c]

print('Шифртекст:', CT)

CT = input('Введите шифртекст: ')
OT = ''

for i in range(len(CT)):
    n = V.index(CT[i])
    c = (n - 4) * 26 % 33
    OT = OT + V[c]

print('Расшифровка:', OT)
