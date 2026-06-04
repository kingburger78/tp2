import pytest
from Ingredient import Ingredient
from Recipe import Recipe
from ShoppingList import ShoppingList


class TestIngredient:
    def test_creation(self):
        ingredient = Ingredient("Мука", 500.0, "г")
        assert ingredient.name == "Мука"
        assert ingredient.quantity == 500.0
        assert ingredient.unit == "г"

    def test_str(self):
        ingredient = Ingredient("Мука", 500.0, "г")
        assert str(ingredient) == "Мука: 500.0 г"

    def test_eq_diff_quantity(self):
        i1 = Ingredient("Мука", 500.0, "г")
        i2 = Ingredient("Мука", 100.0, "г")
        assert i1 == i2

    def test_eq_diff_name(self):
        i1 = Ingredient("Мука", 500.0, "г")
        i2 = Ingredient("Сахар", 500.0, "г")
        assert i1 != i2

    def test_eq_diff_unit(self):
        i1 = Ingredient("Мука", 500.0, "г")
        i2 = Ingredient("Мука", 500.0, "кг")
        assert i1 != i2
