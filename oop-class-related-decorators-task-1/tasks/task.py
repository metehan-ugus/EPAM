from abc import ABC
from abc import abstractmethod


class Vehicle(ABC):
    def __init__(
            self,
            brand_name: str,
            year_of_issue: int,
            base_price: int,
            mileage: int
    ):
        self.brand_name = brand_name
        self.year_of_issue = year_of_issue
        self.base_price = base_price
        self.mileage = mileage

    @abstractmethod
    def wheels_num(self) -> int:
        """Return number of wheels for the vehicle."""
        raise NotImplementedError

    def vehicle_type(self) -> str:
        """Return '<brand_name> <ClassName>' (e.g., 'Toyota Car')."""
        return f"{self.brand_name} {self.__class__.__name__}"

    def is_motorcycle(self) -> bool:
        """Return True if the vehicle has exactly 2 wheels."""
        return self.wheels_num() == 2

    @property
    def purchase_price(self) -> float:
        """
        Return purchase price: base_price - 0.1 * mileage,
        but not less than 100_000.
        """
        price = self.base_price - 0.1 * self.mileage
        return price if price >= 100_000 else 100_000.0


# Don't change class implementation
class Car(Vehicle):
    def wheels_num(self):
        return 4


# Don't change class implementation
class Motorcycle(Vehicle):
    def wheels_num(self):
        return 2


# Don't change class implementation
class Truck(Vehicle):
    def wheels_num(self):
        return 10


# Don't change class implementation
class Bus(Vehicle):
    def wheels_num(self):
        return 6
