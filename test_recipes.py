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


class TestRecipe:
    def test_creation(self):
        ingredients = [Ingredient("Мука", 500, "г")]
        recipe = Recipe("Мука", ingredients)
        assert recipe.title == "Мука"
        assert len(recipe.ingredients) == 1

    def test_add_ingredient_new(self):
        recipe = Recipe("Мука", [])
        ingredient = Ingredient("Мука", 500, "г")
        recipe.add_ingredient(ingredient)
        assert len(recipe.ingredients) == 1
        assert recipe.ingredients[0].quantity == 500

    def test_add_ingredient_existing(self):
        ingredients = [Ingredient("Мука", 500, "г")]
        recipe = Recipe("Мука", ingredients)
        new_ingredient = Ingredient("Мука", 100, "г")
        recipe.add_ingredient(new_ingredient)
        assert len(recipe.ingredients) == 1
        assert recipe.ingredients[0].quantity == 600

    def test_scale_new_object(self):
        ingredients = [Ingredient("Мука", 500, "г")]
        recipe = Recipe("Мука", ingredients)
        scaled_recipe = recipe.scale(2)
        assert scaled_recipe is not recipe
        assert recipe.ingredients[0].quantity == 500
        assert scaled_recipe.ingredients[0].quantity == 1000

    def test_scale_multiple(self):
        ingredients = [Ingredient("Мука", 500, "г"), Ingredient("Вода", 200, "мл")]
        recipe = Recipe("Мука", ingredients)
        scaled = recipe.scale(1.5)
        assert scaled.ingredients[0].quantity == 750
        assert scaled.ingredients[1].quantity == 300

    def test_scale_invalid_ratio(self):
        ingredients = [Ingredient("Мука", 500, "г")]
        recipe = Recipe("Мука", ingredients)
        with pytest.raises(ValueError):
            recipe.scale(-1)

    def test_len(self):
        ingredients = [
            Ingredient("Мука", 500, "г"),
            Ingredient("Мука", 100, "г"),
            Ingredient("Вода", 200, "мл"),
            Ingredient("Сахар", 3000, "г")
        ]
        recipe = Recipe("Сахарный угар", ingredients)
        assert len(recipe) == 3
