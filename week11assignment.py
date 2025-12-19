def craft_item(inventory, recipes, item_name):
    if item_name not in recipes:
        raise KeyError("Recipe unknown")
    recipe_dict = recipes[item_name]
    for ingredient, required_qty in recipe_dict.items():
        if ingredient in inventory and inventory[ingredient] >= required_qty:
            continue
        else:
            raise ValueError("Missing ingredients")
    for ingredient, required_qty in recipe_dict.items():
        inventory[ingredient] -= required_qty
    inventory[item_name] = inventory.get(item_name, 0) + 1
    return f"Crafted {item_name}"

def  craft_batch(inventory, recipes, to_craft_list):
    results = []
    for item in to_craft_list:
        try:
            craft = craft_item(inventory, recipes, item)
            results.append(craft)
        except KeyError as e:
            print(e)
        except ValueError as e:
            print(e)
    return results


# Format: {Item: {Ingredient: Qty, Ingredient: Qty}}
recipes = {
    "Sword": {"Iron": 2, "Wood": 1},
    "Shield": {"Wood": 4}
}

# Current Inventory
inventory = {"Iron": 5, "Wood": 2, "Sword": 0}

queue = [
    "Sword",        # Valid. Consumes 2 Iron, 1 Wood. (Rem: 3 Iron, 1 Wood)
    "Shield",       # Error: Needs 4 Wood, have 1.
    "LaserGun",     # Error: Recipe unknown
    "Sword"         # Valid: Needs 1 Wood, have 1. Needs 2 Iron, have 3.
]
print(craft_batch(inventory, recipes, queue))