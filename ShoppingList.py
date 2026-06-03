from Ingredient import Ingredient
from Recipe import Recipe


class ShoppingList:
    def __init__(self):
        self._items = list()

    def add_recipe(self, recipe: Recipe, portions: float) -> None:
        if portions <= 0:
            raise ValueError("Количество порций должно быть положительным")

        scaled_recipe = recipe.scale(portions)
        for ingredient in scaled_recipe.ingredients:
            self._items.append((ingredient, recipe.title))

    def remove_recipe(self, title: str) -> None:
        self._items = [item for item in self._items if item[1] != title]

    def get_list(self):
        quantity_dict = {}

        for ingredient, recipe_title in self._items:
            key = (ingredient.name, ingredient.unit)
            if key in quantity_dict:
                quantity_dict[key] += ingredient.quantity
            else:
                quantity_dict[key] = ingredient.quantity

        result = []
        for (name, unit), quantity in quantity_dict.items():
            result.append(Ingredient(name, quantity, unit))

        result.sort(key=lambda x: x.name)
        return result

    def __add__(self, other):
        new_shopping_list = ShoppingList()
        new_shopping_list._items = self._items.copy() + other._items.copy()
        return new_shopping_list
