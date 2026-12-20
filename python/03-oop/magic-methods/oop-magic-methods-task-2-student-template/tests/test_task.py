import pytest


def test_bird_walk(task):
    assert task.Bird("Any").walk() == "Any bird can walk"


def test_non_flying_bird(task):
    p = task.NonFlyingBird("Penguin", "fish")
    assert p.swim() == "Penguin bird can swim"
    assert p.eat() == "It eats mostly fish"
    with pytest.raises(AttributeError):
        p.fly()


def test_flying_bird(task):
    c = task.FlyingBird("Canary")
    assert str(c) == "Canary bird can walk and fly"
    assert c.eat() == "It eats mostly grains"
    assert c.walk() == "Canary bird can walk"


def test_super_bird(task):
    s = task.SuperBird("Gull")
    assert str(s) == "Gull bird can walk, swim and fly"
    assert s.eat() == "It eats mostly fish"
    assert s.walk() == "Gull bird can walk"
    assert s.swim() == "Gull bird can swim"
    assert s.fly() == "Gull bird can fly"


def test_hierarchy(task):
    assert issubclass(task.FlyingBird, task.Bird)
    assert issubclass(task.NonFlyingBird, task.Bird)
    assert issubclass(task.SuperBird, task.FlyingBird)
    assert issubclass(task.SuperBird, task.NonFlyingBird)
