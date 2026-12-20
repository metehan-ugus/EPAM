from typing import Dict, Any, Callable, Iterable

DataType = Iterable[Dict[str, Any]]
ModifierFunc = Callable[[DataType], DataType]


def query(data: DataType, selector: ModifierFunc,
          *filters: ModifierFunc) -> DataType:
    """
    Query data with column selection and filters

    :param data: List of dictionaries with columns and values
    :param selector: result of `select` function call
    :param filters: Any number of results of `field_filter` function calls
    :return: Filtered data
    """
    # 1) Tüm filtreleri sırayla uygula
    filtered: DataType = data
    for f in filters:
        filtered = f(filtered)

    # 2) Sonuçta seçici (select) fonksiyonunu uygula
    return selector(filtered)


def select(*columns: str) -> ModifierFunc:
    """Return function that selects only specific columns from dataset"""
    def _selector(data: DataType) -> DataType:
        # Her kayıtta sadece istenen sütunları, varsa, aynı sırayla al
        return [ {col: row[col] for col in columns if col in row} for row in data ]
    return _selector


def field_filter(column: str, *values: Any) -> ModifierFunc:
    """Return function that filters specific column to be one of `values`"""
    value_set = set(values)
    def _filter(data: DataType) -> DataType:
        # Sütunu olmayan veya değeri value_set içinde olmayan kayıtları ele
        return [ row for row in data if column in row and row[column] in value_set ]
    return _filter


def test_query():
    friends = [
        {'name': 'Sam', 'gender': 'male', 'sport': 'Basketball'}
    ]
    value = query(
        friends,
        select(*('name', 'gender', 'sport')),
        field_filter(*('sport', *('Basketball', 'volleyball'))),
        field_filter(*('gender', *('male',))),
    )
    assert [{'gender': 'male', 'name': 'Sam', 'sport': 'Basketball'}] == value


if __name__ == "__main__":
    test_query()
