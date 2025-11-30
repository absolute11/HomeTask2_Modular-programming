in_stock = {
    "coffee": 3,
    "milk": 5,
    "cream": 4
}

recipes = {
    "Эспрессо": {"coffee": 1, "milk": 0, "cream": 0},
    "Капучино": {"coffee": 1, "milk": 3, "cream": 0},
    "Макиато": {"coffee": 2, "milk": 1, "cream": 0},
    "Кофе по-венски": {"coffee": 1, "milk": 0, "cream": 2},
    "Латте Макиато": {"coffee": 1, "milk": 2, "cream": 1},
    "Кон Панна": {"coffee": 1, "milk": 0, "cream": 1},
}


def can_make(drink_name):
    recipe = recipes[drink_name]
    for ingr, amount in recipe.items():
        if in_stock.get(ingr, 0) < amount:
            return False
    return True


def make_drink(drink_name):
    recipe = recipes[drink_name]
    for ingr, amount in recipe.items():
        in_stock[ingr] -= amount


def order(preferences):
    for drink in preferences:
        if drink in recipes and can_make(drink):
            make_drink(drink)
            return drink
    return "К сожалению, не можем предложить Вам напиток"


