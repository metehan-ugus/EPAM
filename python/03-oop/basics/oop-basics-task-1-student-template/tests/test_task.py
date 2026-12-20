def test_set_and_get_value(task):
    field = task.Field()
    field.set_value(42)
    assert field.get_value() == 42


def test_value_can_be_changed(task):
    field = task.Field()
    field.set_value("a")
    field.set_value("b")
    assert field.get_value() == "b"


def test_value_is_private(task):
    field = task.Field()
    field.set_value(1)
    assert not hasattr(field, "__value")
    assert not hasattr(field, "value")
