class BaseConverter:
    def __init__(self, from_base: int, to_base: int):
        if from_base < 2 or to_base < 2:
            raise ValueError("Минимальное основание сс 2")
        if from_base > 36 or to_base > 36:
            raise ValueError("Максимальное основание сс 36")
        self.from_base = from_base
        self.to_base = to_base

    def convert(self, number_str: str) -> str:
        if not number_str:
            raise ValueError("Входная строка не может быть пустой")
        number_str = number_str.strip()
        if not number_str:
            raise ValueError("Входная строка не может быть пустой или состоять только из пробелов.")


        decimal = 0
        number_str = number_str.upper()
        digits_from = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[:self.from_base]
        for i, char in enumerate(reversed(number_str)):
            if char not in digits_from:
                raise ValueError(f"Неккоректное основание '{char}' для основания {self.from_base}")
            decimal += digits_from.index(char) * (self.from_base ** i)

        if decimal == 0:
            return '0'

        result = ''
        digits_to = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[:self.to_base]
        while decimal > 0:
            remainder = decimal % self.to_base
            result = digits_to[remainder] + result
            decimal //= self.to_base

        return result