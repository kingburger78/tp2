from Recipe import Recipe


class DietaryRecipe(Recipe):
    def __init__(self, title: str, diet_type: str, ingredients=None):
        super().__init__(title, ingredients)
        self.diet_type = diet_type

    def scale(self, ratio: float):
        temp_recipe = super().scale(ratio)
        return DietaryRecipe(temp_recipe.title, self.diet_type, temp_recipe.ingredients)

    def __str__(self):
        res = f"[{self.diet_type}] {self.title}\n"
        for elem in self.ingredients:
            res += str(elem) + "\n"
        return res
