import pytest


@pytest.fixture
def book(task):
    return task.Book("William Faulkner", "The Sound and the Fury", 12)


def test_attributes(book):
    assert f"Author='{book.author}', Name='{book.name}', Price='{book.price}'" == (
        "Author='William Faulkner', Name='The Sound and the Fury', Price='12'")


def test_price_change(book):
    book.price = 55
    assert book.price == 55


def test_price_bounds_inclusive(book):
    book.price = 0
    assert book.price == 0
    book.price = 100
    assert book.price == 100


@pytest.mark.parametrize("price", [-12, 101])
def test_price_out_of_range(book, price):
    with pytest.raises(ValueError, match="Price must be between 0 and 100."):
        book.price = price
    assert book.price == 12


def test_author_immutable(book):
    with pytest.raises(ValueError, match="Author can not be changed."):
        book.author = "new author"
    assert book.author == "William Faulkner"


def test_name_immutable(book):
    with pytest.raises(ValueError, match="Name can not be changed."):
        book.name = "new name"
    assert book.name == "The Sound and the Fury"


def test_initial_price_out_of_range(task):
    with pytest.raises(ValueError):
        task.Book("A", "B", 101)
