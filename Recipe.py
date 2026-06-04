import Ingredient


class Recipe:
    def __init__(self, title: str, ingredients: list):
        self.title = title
        self.ingredients = ingredients

    def add_ingredient(self, ingredient: Ingredient) -> None:
        exists = False
        for elem in self.ingredients:
            if elem == ingredient:
                elem.quantity += ingredient.quantity
                exists = True
                break
        if not exists:
            self.ingredients.append(ingredient)

    @staticmethod
    def is_valid_ratio(ratio) -> bool:
        try:
            ratio = float(ratio)
        except (ValueError, TypeError):
            raise ValueError("Пропорция должна быть числом")

        if ratio <= 0:
            raise ValueError("Пропорция должна быть положительным числом")
        return True

    def scale(self, ratio: float):
        if self.is_valid_ratio(ratio):
            temp_list = list()
            for elem in self.ingredients:
                temp_list.append(Ingredient.Ingredient(elem.name, elem.quantity * ratio, elem.unit))
            return Recipe(self.title, temp_list)
        return self

    def __len__(self):
        unique = set()
        for elem in self.ingredients:
            unique.add((elem.name, elem.unit))
        return len(unique)

    def __str__(self):
        res = self.title + "\n"
        for elem in self.ingredients:
            res += str(elem) + "\n"
        return res
