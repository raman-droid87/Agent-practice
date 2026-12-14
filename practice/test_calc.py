from calc import average, slugify


def test_average():
    assert average([2, 4, 6]) == 4


def test_average_empty():
    assert average([]) == 0


def test_slugify():
    assert slugify("Hello  World!") == "hello-world"