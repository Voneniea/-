import pytest
from linked_set import LinkedSet


@pytest.fixture
def empty_set():
    return LinkedSet()


@pytest.fixture
def set_with_elements():
    s = LinkedSet()
    s.add(10)
    s.add(20)
    s.add(30)
    s.add(40)
    return s


def test_add_new_element(empty_set):
    empty_set.add(42)
    assert empty_set.contains(42)
    assert empty_set.size() == 1
    assert str(empty_set) == "{42}"


def test_add_duplicate(set_with_elements):
    initial_size = set_with_elements.size()
    set_with_elements.add(20)  # уже есть
    assert set_with_elements.size() == initial_size  # размер не изменился


def test_remove_existing(set_with_elements):
    set_with_elements.remove(20)
    assert not set_with_elements.contains(20)
    assert set_with_elements.size() == 3
    assert str(set_with_elements) == "{40, 30, 10}"


def test_remove_head(set_with_elements):
    set_with_elements.remove(10)
    assert not set_with_elements.contains(10)
    assert set_with_elements.size() == 3


def test_remove_non_existing(empty_set):
    with pytest.raises(ValueError):
        empty_set.remove(999)


def test_remove_non_existing_in_filled(set_with_elements):
    with pytest.raises(ValueError):
        set_with_elements.remove(999)


def test_contains(empty_set, set_with_elements):
    assert not empty_set.contains(1)
    assert set_with_elements.contains(30)
    assert not set_with_elements.contains(50)


def test_size_and_is_empty(empty_set, set_with_elements):
    assert empty_set.size() == 0
    assert empty_set.is_empty()
    assert set_with_elements.size() == 4
    assert not set_with_elements.is_empty()


def test_multiple_operations():
    s = LinkedSet()
    s.add("apple")
    s.add(100)
    s.add(3.14)
    s.add("apple")  # дубликат
    assert s.size() == 3
    assert s.contains("apple")
    assert s.contains(100)
    assert s.contains(3.14)

    s.remove(100)
    assert s.size() == 2
    assert not s.contains(100)