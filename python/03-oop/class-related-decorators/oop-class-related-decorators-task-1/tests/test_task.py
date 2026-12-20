import pytest


@pytest.fixture
def vehicles(task):
    return (
        task.Car(brand_name="Toyota", year_of_issue=2020, base_price=1_000_000, mileage=150_000),
        task.Motorcycle(brand_name="Suzuki", year_of_issue=2015, base_price=800_000, mileage=35_000),
        task.Truck(brand_name="Scania", year_of_issue=2018, base_price=15_000_000, mileage=850_000),
        task.Bus(brand_name="MAN", year_of_issue=2000, base_price=10_000_000, mileage=950_000),
    )


def test_vehicle_type(vehicles):
    assert [v.vehicle_type() for v in vehicles] == [
        "Toyota Car", "Suzuki Motorcycle", "Scania Truck", "MAN Bus"]


def test_is_motorcycle(vehicles):
    assert [v.is_motorcycle() for v in vehicles] == [False, True, False, False]


def test_purchase_price_property(vehicles):
    assert [v.purchase_price for v in vehicles] == [985000.0, 796500.0, 14915000.0, 9905000.0]


def test_purchase_price_minimum(task):
    car = task.Car(brand_name="Lada", year_of_issue=1990, base_price=150_000, mileage=1_000_000)
    assert car.purchase_price == 100_000


def test_vehicle_is_abstract(task):
    with pytest.raises(TypeError):
        task.Vehicle(brand_name="X", year_of_issue=2020, base_price=1, mileage=1)
