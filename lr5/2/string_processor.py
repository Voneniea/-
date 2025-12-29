class StringProcessor:
    def insert_substring(self, s: str, sub: str, pos: int) -> str:
        # 1: Вход в метод
        if pos < 0:  # 2: Проверка pos < 0
            pos = 0    # 3: Установка pos = 0 (ветвь true)
        if pos > len(s):  # 4: Проверка pos > len(s)
            pos = len(s)  # 5: Установка pos = len(s) (ветвь true)
        # 6: Возврат результата (всегда выполняется)
        return s[:pos] + sub + s[pos:]