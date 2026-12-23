def to_roman(number):
    symbols = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]
    result = ""
    for value, symbol in symbols:
        while number >= value:
            result += symbol
            number -= value
    return result


def to_number(text):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    right = 0
    for symbol in reversed(text):
        if symbol not in values:
            return None
        value = values[symbol]
        if value < right:
            total -= value
        else:
            total += value
        right = value

    # Reject nonstandard forms such as IIII and IC.
    if 1 <= total <= 3999 and to_roman(total) == text:
        return total
    return None


if __name__ == "__main__":
    numeral = input("Enter a Roman numeral: ").strip().upper()
    result = to_number(numeral)
    if result is None:
        print("Invalid Roman numeral.")
    else:
        print("Decimal Value:", result)
