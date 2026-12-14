def ascii_code(c: str) -> int:
    return list(map(int, bytes(c, encoding='cp1251')))[0]


def ascii_char(n: int) -> str:
    return bytes([n]).decode(encoding='cp1251')


def reset_random8():
    """
    Устанавливает генератор псевдо-случайных чисел в исходное состояние
    """
    global T

    T = 7


def get_random8() -> int:
    """
    Возвращает псевдо-случайное число от 0..255 (8 bit)
    """
    global T

    result = T
    T = (25 * T + 37) % 256

    return result


reset_random8()


if __name__ == "__main__":
    OT = input('Введите открытый текст: ')
    reset_random8()
    CT = ''
    print('Гамма: ', end='')

    for i in range(len(OT)):
        t = get_random8()
        n = (ascii_code(OT[i]) + t) % 256
        CT = CT + ascii_char(n)
        print(t, end=' ')

    print('\nШифртекст:', CT)

    CT = input('Введите шифртекст: ')
    reset_random8()
    OT = ''
    print('Гамма: ', end='')

    for i in range(len(CT)):
        t = get_random8()
        n = (ascii_code(CT[i]) - t) % 256
        OT = OT + ascii_char(n)
        print(t, end=' ')

    print('\nРасшифровка:', OT)
