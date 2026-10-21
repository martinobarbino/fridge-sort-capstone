# Sorting food into bins
Food_Definition = {
    "dairy": {"milk", "cheese", "yogurt", "cream"},
    "produce": {"apple", "banana", "carrot", "lettuce", "spinach", "grapes"},
    "meat": {"chicken", "beef", "pork", "fish", "turkey"},
    "condiments": {"ketchup", "mustard", "sauce"},
    "frozen": {"pizza", "ice cream", "veggies"},
    "ready-to-eat": {"leftovers", "salad", "microwave"},
    "bread": {"bread", "bagels", "crossiant", "english muffins"},
    "drinks": {"orange-juice", "lemonade"},
    "other": [] #all other foods
}

# Fridge Layout
Fridge_Layout = {
    "top_shelf": {"ready-to-eat"},
    "middle_shelf": {"dairy"},
    "bottom_shelf": {"meat", },
    "drawer": {"produce"},
    "freezer": {"frozen"},
    "door": {"condiments", "drinks"},
    "outside": {"bread"},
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
        