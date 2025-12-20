# Файл: ascii_inspector.py
# Автор: Овсянников Дмитрий Константинович
# Вариант: 17
# Описание: Программа выводит ASCII-коды символов слова в DEC, BIN, HEX

def run_ascii_inspector():
    print("\n=== ASCII Inspector ===")
    word = input("Введите слово: ").strip()
    
    print("\nРезультат:")
    print("-" * 40)
    print(f"{'Символ':<10} {'DEC':<6} {'BIN':<12} {'HEX':<6}")
    print("-" * 40)
    
    for char in word:
        dec = ord(char)  # Получаем ASCII-код
        bin_str = bin(dec)[2:].zfill(8)  # Двоичное представление, 8 бит
        hex_str = hex(dec)[2:].upper()   # Шестнадцатеричное, без 0x, большие буквы
        
        print(f"{char:<10} {dec:<6} {bin_str:<12} {hex_str:<6}")
    
    print("-" * 40)

if __name__ == "__main__":
    run_ascii_inspector()
