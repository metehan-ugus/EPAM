import pytest


@pytest.fixture
def pages(task):
    return task.Pagination('Your beautiful text', 5)


def test_counts(pages):
    assert pages.page_count == 4
    assert pages.item_count == 19


def test_count_items_on_page(pages):
    assert pages.count_items_on_page(0) == 5
    assert pages.count_items_on_page(3) == 4


def test_count_items_on_missing_page(pages):
    with pytest.raises(Exception, match="Invalid index. Page is missing"):
        pages.count_items_on_page(4)


def test_find_page(pages):
    assert pages.find_page('Your') == [0]
    assert pages.find_page('e') == [1, 3]
    assert pages.find_page('beautiful') == [1, 2]


def test_find_missing(pages):
    with pytest.raises(Exception, match="'great' is missing on the pages"):
        pages.find_page('great')


def test_display_page(pages):
    assert pages.display_page(0) == 'Your '
    assert pages.display_page(3) == 'text'


def test_display_missing_page(pages):
    with pytest.raises(Exception, match="Invalid index. Page is missing"):
        pages.display_page(4)
