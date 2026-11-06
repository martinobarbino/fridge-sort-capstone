# Sorting food into bins
# Food_Definition = {
#     "dairy": {"milk", "cheese", "yogurt"},
#     "produce": {"apple", "banana", "carrot", "lettuce", "spinach", "grapes"},
#     "meat": {"chicken", "beef", "pork", "fish", "turkey"},
#     "condiments": {"ketchup", "mustard", "sauce"},
#     "frozen": {"pizza", "ice cream"},
#     "ready-to-eat": {"leftovers", "salad", "microwave"},
#     "bread": {"bread", "bagels"},
#     "drinks": {"orange-juice", "lemonade"},
#     "other": [] #all other foods
# }

# Fridge Layout
Fridge_Layout = {
    "top_shelf": {"leftovers", "salad", "cheese", "butter" },
    "middle_shelf": {"chicken", "burger", "turkey", "fish", "hotdog"},
    "bottom_shelf": {"eggs", "milk", "raw chicken", "raw fish", "raw turkey", "beef"},
    "drawer": {"apple", "carrot", "lettuce", "spinach", "grapes", "lemon"},
    "freezer": {"pizza", "ice cream"},
    "door": {"ketchup", "mustard", "orange-juice", "lemonade"},
    "pantry": {"bread", "banana", "tomato", "garlic", "bagels"},
    "misc": set() # all other food 
}


def sort_food(food_list, fridge_assortment):
    sorted_bins = {}
    for x in fridge_assortment:
        sorted_bins[x] = []

    for food in food_list:
        food_lower = food.lower()
        placed = False

        # figuring out what kind of food it is
        food_category = None
        for category, buzzwords in Food_Definition.items():
            if any(keyword in food_lower for keyword in buzzwords):
                food_category = category
                break

        # placing the food into the specific fridge section
        if food_category:
            for section, in_fridge in Fridge_Layout.items():
                if food_category in in_fridge:
                    sorted_bins[section].append(food)
                    placed = True
                    break

        #if the food did not fit into any predefined bins
        if not placed:
            sorted_bins["misc"].append(food)

    return sorted_bins
        