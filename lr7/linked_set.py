class Node:
    """Узел односвязного списка"""
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedSet:
    """
    Множество, реализованное на базе односвязного списка.
    Гарантирует уникальность элементов.
    """
    def __init__(self):
        self.head = None
        self._size = 0

    def add(self, value):
        """Добавляет элемент в множество, если его ещё нет"""
        if self.contains(value):
            return  # дубликат не добавляем

        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def remove(self, value):
        """Удаляет элемент из множества. Если элемента нет — возбуждает ValueError"""
        if self.head is None:
            raise ValueError(f"Элемент {value} не найден")

        if self.head.value == value:
            self.head = self.head.next
            self._size -= 1
            return

        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                self._size -= 1
                return
            current = current.next

        raise ValueError(f"Элемент {value} не найден")

    def contains(self, value) -> bool:
        """Проверяет наличие элемента в множестве"""
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def size(self) -> int:
        """Возвращает количество элементов в множестве"""
        return self._size

    def is_empty(self) -> bool:
        """Проверяет, пустое ли множество"""
        return self._size == 0

    def __str__(self) -> str:
        """Строковое представление для отладки"""
        elements = []
        current = self.head
        while current is not None:
            elements.append(str(current.value))
            current = current.next
        return "{" + ", ".join(elements) + "}"

    def __repr__(self):
        return self.__str__()