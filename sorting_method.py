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
    "top_shelf": {"Hot Dog", "Yogurt", "Leftovers", "Salad", "Cheese", "Butter" },
    "middle_shelf": {"Watermelon", "Chicken", "Burger", "Turkey", "Fish", "Hotdog"},
    "bottom_shelf": {"Pork", "Bacon", "Eggs", "Milk", "Raw Chicken", "Raw Fish", "Raw Turkey", "Ground Beef"},
    "drawer": {"Orange", "Apple", "Carrot", "Lettuce", "Spinach", "Grapes", "Lemon"},
    "freezer": {"Pizza", "Ice Cream"},
    "door": {"Ketchup", "Mustard", "Orange-juice", "Lemonade"},
    "pantry": {"Beans", "Rice", "Bread", "Banana", "Tomato", "Garlic", "Bagels"},
    "misc": set() # all other food 
}



# sorting our food into curtain bins/places in the fridge
# takes an input of the unsorted food list that the user inputs
# iterates through the food idivudially comparing each food item to where it would 
# go in the different fridge areas, if it mathes it is added that empty sections
# dictionary called section[] with that area now being an array with the user inputed
# food
def sort_food(food_list):

    sorted_bins = {
        section: [] for section in Fridge_Layout
    }

    for food in food_list:
        placed = False

        for section, foods in Fridge_Layout.items():

            if food in foods:
                sorted_bins[section].append(food)
                placed = True
                break

        if not placed:
            sorted_bins["misc"].append(food)

    return sorted_bins


        
