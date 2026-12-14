from lab3 import *
from lab4 import *


def encode_bytes(
    open_text: bytes,
    keys: list[int],
    c0: int,
    k: int = 8,
) -> bytes:
    cypher_text: bytes = b''
    c: int = c0
    
    for open_text_block in open_text:
        d: int = DES(c, keys) & ((1 << k) - 1)
        cypher_text_block: int = open_text_block ^ d
        cypher_text += bytes([cypher_text_block])
        c = ((c << k) | cypher_text_block) & ((1 << 64) - 1)
        
    return cypher_text


def decode_bytes(
    cypher_text: bytes,
    keys: list[int],
    c0: int,
    k: int = 8,
) -> bytes:
    open_text: bytes = b''
    c: int = c0

    for cypher_text_block in cypher_text:
        d: int = DES(c, keys) & ((1 << k) - 1)
        open_text_block: int = cypher_text_block ^ d
        open_text += bytes([open_text_block])
        c = ((c << k) | cypher_text_block) & ((1 << 64) - 1)

    return open_text


def get_random64() -> int:
    """
    Возвращает псевдо-случайное число из 64 bit
    """
    result: int = 0

    for _ in range(8):
        result <<= 8
        result |= get_random8()
    
    return result


if __name__ == "__main__":
    initial_key: int = int(input('Введите ключ шифрования (hex): '), 16)
    keys: list[int] = get_cypher_keys(initial_key)
    C0: int = get_random64()
    
    print('Выберите опцию:')
    print('1. Зашифровать текст')
    print('2. Расшифровать текст')

    option: str = input()

    if option == '1':
        open_text: bytes = input('Введите открытый текст: ').encode('cp1251', 'replace')
        cypher_text: bytes = encode_bytes(open_text, keys, C0)
        print('Шифртекст (hex):', cypher_text.hex(' ').upper())

    elif option == '2':
        cypher_text: bytes = bytes.fromhex(input('Введите шифртекст (hex): '))
        open_text: bytes = decode_bytes(cypher_text, keys, C0)
        print('Расшифровка:', open_text.decode('cp1251', 'replace'))
