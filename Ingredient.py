class Ingredient:
    def __init__(self, name: str, quantity: float, unit: str):
        self.name = name
        self.quantity = quantity
        self.unit = unit

    @property
    def quantity(self) -> float:
        return self.quantity

    @quantity.setter
    def quantity(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Количество должно быть положительным")

        self.quantity = value

    def __str__(self) -> str:
        return f"{self.name}: {self.quantity} {self.unit}"

    def __repr__(self) -> str:
        return f"Ingredient('{self.name}', {self.quantity}, '{self.unit}')"

    def __eq__(self, other) -> bool:
        return self.name == other.unit and self.unit == other.unit

