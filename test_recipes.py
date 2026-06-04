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


class TestShoppingList:
    def test_add_recipe_valid(self):
        ingredients = [Ingredient("Мука", 500, "г")]
        recipe = Recipe("Мука", ingredients)
        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe, 2)
        assert len(shopping_list._items) == 1
        ingredient, title = shopping_list._items[0]
        assert ingredient.quantity == 1000
        assert title == "Мука"

    def test_add_recipe_invalid(self):
        ingredients = [Ingredient("Мука", 500, "г")]
        recipe = Recipe("Мука", ingredients)
        shopping_list = ShoppingList()
        with pytest.raises(ValueError, match="Количество порций должно быть положительным"):
            shopping_list.add_recipe(recipe, -1)

    def test_remove_recipe_exists(self):
        ingredients1 = [Ingredient("Мука", 500, "г")]
        recipe1 = Recipe("Мука", ingredients1)
        ingredients2 = [Ingredient("Яйцо", 1, "шт")]
        recipe2 = Recipe("Яйцо", ingredients2)

        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe1, 1)
        shopping_list.add_recipe(recipe2, 1)

        assert len(shopping_list._items) == 2

        shopping_list.remove_recipe("Мука")
        assert len(shopping_list._items) == 1
        assert shopping_list._items[0][1] == "Яйцо"

    def test_remove_recipe_not_exists(self):
        ingredients = [Ingredient("Мука", 500, "г")]
        recipe = Recipe("Мука", ingredients)
        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe, 1)

        shopping_list.remove_recipe("ААА")
        assert len(shopping_list._items) == 1

    def test_get_list_sums_equal(self):
        ingredients1 = [Ingredient("Мука", 500, "г")]
        recipe1 = Recipe("Мука1", ingredients1)
        ingredients2 = [Ingredient("Мука", 300, "г")]
        recipe2 = Recipe("Мука2", ingredients2)

        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe1, 1)
        shopping_list.add_recipe(recipe2, 1)

        result = shopping_list.get_list()
        assert len(result) == 1
        assert result[0].name == "Мука"
        assert result[0].quantity == 800
        assert result[0].unit == "г"

    def test_get_list_sort(self):
        ingredients1 = [Ingredient("А", 3, "шт")]
        recipe1 = Recipe("А", ingredients1)
        ingredients2 = [Ingredient("Б", 2, "шт")]
        recipe2 = Recipe("Б", ingredients2)
        ingredients3 = [Ingredient("В", 4, "шт")]
        recipe3 = Recipe("В", ingredients3)

        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe1, 1)
        shopping_list.add_recipe(recipe2, 1)
        shopping_list.add_recipe(recipe3, 1)

        result = shopping_list.get_list()
        names = [i.name for i in result]
        assert names == sorted(names)

    def test_add_correct_merge(self):
        ingredients1 = [Ingredient("Мука", 500, "г")]
        recipe1 = Recipe("Мука", ingredients1)
        ingredients2 = [Ingredient("Вода", 200, "мл")]
        recipe2 = Recipe("Вода", ingredients2)

        list1 = ShoppingList()
        list1.add_recipe(recipe1, 1)
        list2 = ShoppingList()
        list2.add_recipe(recipe2, 1)

        combined = list1 + list2

        assert len(combined._items) == 2

    def test_add_not_change_original(self):
        ingredients1 = [Ingredient("Мука", 500, "г")]
        recipe1 = Recipe("Мука", ingredients1)
        ingredients2 = [Ingredient("Вода", 200, "мл")]
        recipe2 = Recipe("Вода", ingredients2)

        list1 = ShoppingList()
        list1.add_recipe(recipe1, 1)
        list2 = ShoppingList()
        list2.add_recipe(recipe2, 1)

        combined = list1 + list2

        assert len(list1._items) == 1
        assert len(list2._items) == 1
