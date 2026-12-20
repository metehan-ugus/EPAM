from __future__ import annotations
from typing import Type


class Currency:
    """
    1 EUR = 2 USD = 100 GBP

    1 EUR = 2 USD    ;  1 EUR = 100 GBP
    1 USD = 0.5 EUR  ;  1 USD = 50 GBP
    1 GBP = 0.02 USD ;  1 GBP = 0.01 EUR
    """

    code: str = "CUR"
    rate_to_eur: float = 1.0

    def __init__(self, value: float):
        self.value = float(value)

    @classmethod
    def course(cls, other_cls: Type[Currency]) -> str:
        amount_other = cls.rate_to_eur / other_cls.rate_to_eur
        return f"{amount_other} {other_cls.code} for 1 {cls.code}"

    def _as_eur(self) -> float:
        return self.value * self.rate_to_eur

    def to_currency(self, other_cls: Type[Currency]):
        eur_amount = self._as_eur()
        other_value = eur_amount / other_cls.rate_to_eur
        return other_cls(other_value)

    def __str__(self) -> str:
        return f"{self.value} {self.code}"

    def __add__(self, other: Currency):
        if not isinstance(other, Currency):
            return NotImplemented
        other_in_self = other.to_currency(self.__class__).value
        return self.__class__(self.value + other_in_self)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Currency):
            return NotImplemented
        return self._as_eur() == other._as_eur()

    def __lt__(self, other: Currency) -> bool:
        if not isinstance(other, Currency):
            return NotImplemented
        return self._as_eur() < other._as_eur()

    def __gt__(self, other: Currency) -> bool:
        if not isinstance(other, Currency):
            return NotImplemented
        return self._as_eur() > other._as_eur()


class Euro(Currency):
    code = "EUR"
    rate_to_eur = 1.0


class Dollar(Currency):
    code = "USD"
    rate_to_eur = 0.5


class Pound(Currency):
    code = "GBP"
    rate_to_eur = 0.01
