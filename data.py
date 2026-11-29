#food catalog
food_sections = {
    "Produce": ["Apple", "Carrot", "Lettuce", "Spinach", "Grapes", 
                "Watermelon", "Orange", "Lemon"],
    "Dairy": ["Milk", "Cheese", "Yogurt", "Butter"],
    "Protein": ["Chicken", "Burger", "Pork", "Fish", "Turkey", "Eggs", 
                "Raw Fish", "Raw Turkey", "Ground Beef", "Hotdog"],
    "Grains": ["Rice", "Beans"],
    "Condiments": ["Ketchup", "Mustard"],
    "Frozen": ["Pizza", "Ice Cream"],
    "Ready-to-eat": ["Leftovers", "Salad"],
    "Drinks": ["Orange-juice", "Lemonade"],
    "Pantry": ["Banana", "Tomato", "Garlic", "Bread", "Bagels"]
}





# Image dictionary to keep all the different food options
food_images = {
    "Milk": "images/Milk.png",
    "Apple": "images/Apple.png",
    "Banana": "images/Banana.png",
    "Carrot": "images/Carrot.png",
    "Lettuce": "images/Lettuce.png",
    "Spinach": "images/Spinach.png",
    "Grapes": "images/Grapes.png",
    "Cheese": "images/Cheese.png",
    "Yogurt": "images/Yogurt.png",
    "Chicken": "images/Chicken.png",
    "Beef": "images/Beef.png",
    "Pork": "images/Bacon.png",
    "Fish": "images/Fish.png",
    "Turkey": "images/Turkey.png",
    "Rice": "images/Rice.png",
    "Beans": "images/Beans.png",
    "Ketchup": "images/Ketchup.png",
    "Mustard": "images/Mustard.png",
    "Pizza": "images/Pizza.png",
    "Ice Cream": "images/Ice Cream.png",
    "Leftovers": "images/Leftovers.png",
    "Salad": "images/Salad.png",
    "Bread": "images/Bread.png",
    "Bagels": "images/Bagels.png",
    "Orange-juice": "images/Orange-juice.png",
    "Lemonade": "images/Lemonade.png",
    "Hotdog": "images/Hotdog.png",
    "Butter": "images/Butter.png",
    "Watermelon": "images/Watermelon.png",
    "Burger": "images/Burger.png",
    "Bacon": "images/Bacon.png",
    "Eggs": "images/Eggs.png",
    "Raw Chicken": "images/Raw Chicken.png",
    "Raw Fish": "images/Raw Fish.png",
    "Raw Turkey": "images/Raw Turkey.png",
    "Ground Beef": "images/Ground Beef.png",
    "Orange": "images/Orange.png",
    "Lemon": "images/Lemon.png",
    "Tomato": "images/Tomato.png",
    "Garlic": "images/Garlic.png",

}



#Fridge image dictionary
fridge_images = {
    "Mini Fridge": "Mini_Fridge.jpeg",
    "Mini Fridge with Freezer": "Mini_Fridge_Freezer.jpeg",
    "Standard Fridge": "Fridge_Freezer.jpg",
}

#Shelf labels
SHELF_LABELS = {
    "top_shelf": "Top shelf",
    "middle_shelf": "Middle shelf",
    "bottom_shelf": "Bottom shelf",
    "drawer": "Produce drawer",
    "door": "Door",
    "freezer": "Freezer",
    "pantry": "Pantry",
    "misc": "Miscellaneous items",
}

#Details for Shelf labels : FINISH THIS
SHELF_DETAILS = {
    "top_shelf": (
        "The top shelf maintains a consistent temperature and is ideal "
        "for ready-to-eat foods, cooked meats, cheese, and butter.",

        "Maintains food quality and reduces the risk of cross-contamination "
        "by keeping cooked foods above raw meats.",
    ),

    "middle_shelf": (
        "The middle shelf provides a stable, cool environment for foods "
        "that require refrigeration, such as watermelon.",

        "Helps maintain freshness, preserve food quality, and provide "
        "easy access to refrigerated items.",
    ),

    "bottom_shelf": (
        "The bottom shelf is typically one of the coldest areas of the "
        "refrigerator, making it suitable for raw meats, milk, and eggs.",

        "Helps slow bacterial growth and prevents juices from raw meats "
        "from dripping onto ready-to-eat foods.",
    ),

    "drawer": (
        "The produce drawer helps maintain humidity levels suitable "
        "for storing fruits and vegetables.",

        "Reduces moisture loss, prevents produce from drying out, "
        "and helps fruits and vegetables stay fresh longer.",
    ),

    "door": (
        "The refrigerator door experiences frequent temperature "
        "changes, making it best suited for condiments and other "
        "items that are less sensitive to temperature fluctuations.",

        "Provides easy access to frequently used items while reserving "
        "colder refrigerator shelves for more perishable foods.",
    ),

    "freezer": (
        "The freezer stores foods at freezing temperatures. Raw meats "
        "and fish should be stored in airtight freezer-safe containers.",

        "Prevents bacterial growth while frozen, reduces freezer burn, "
        "extends storage life, and helps reduce food waste.",
    ),

    "pantry": (
        "The pantry or countertop is suitable for foods that do not "
        "require immediate refrigeration, such as bananas, whole tomatoes, "
        "garlic, and bread.",

        "Supports proper ripening and maintains food quality while "
        "saving refrigerator space and reducing unnecessary refrigeration.",
    ),

    "misc": (
        "This food does not have a predefined storage location "
        "in our food sorting system.",

        "Following the recommended storage instructions on the food's "
        "packaging can help maintain freshness and reduce food waste.",
    ),
}