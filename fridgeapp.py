import streamlit as st

from fridge_sort_methods import sort_food, Fridge_Layout
from PIL import Image
from pathlib import Path

st.set_page_config(page_title="Fridge Sorter")


#######Style

st.markdown(
    """
    <style>
    /* St. Thomas Purple Background */
    .stApp {
        background-color: #510C76;
        color: white;
    }

    /* Black Buttons */
    div.stButton > button {
        background-color: black;
        color: white;
        border: 2px solid white;
        border-radius: 10px;
    }

    /* Button Hover */
    div.stButton > button:hover {
        background-color: #333333;
        color: white;
        border-color: white;
    }

    /* Make ALL food labels white */
    div[data-testid="stWidgetLabel"],
    div[data-testid="stWidgetLabel"] p,
    div[data-testid="stNumberInput"] label,
    div[data-testid="stNumberInput"] label p {
        color: white !important;
    }

    /* Make expander headings white */
    div[data-testid="stExpander"] summary,
    div[data-testid="stExpander"] summary p {
        color: white !important;
    }

    /* Make general text white */
    .stMarkdown p {
        color: white;
    }

    </style>
    """,
    unsafe_allow_html=True
)


##################################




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
    "Tukey": "images/Turkey.png",
    "Rice": "images/Rice.png",
    "Beans": "images/Beans.png",
    "Ketchup": "images/Ketchup.png",
    "Mustard": "images/Mustard.png",
    "Pizza": "images/Pizza.png",
    "Ice Cream": "images/Ice_Cream.png",
    "Leftovers": "images/Leftovers.png",
    "Salad": "images/Salad.png",
    "Bread": "images/Bread.png",
    "Bagels": "images/Bagels.png",
    "Orange-juice": "images/Orange-juice.png",
    "Lemonade": "images/Lemonade.png"
}


#making title and first image of their fridge
st.title("Fridge Friends Sorting")



#food catalog
food_sections = {
    "Produce": ["Apple", "Banana", "Carrot", "Lettuce", "Spinach", "Grapes"],
    "Dairy": ["Milk", "Cheese", "Yogurt"],
    "Meat": ["Chicken", "Beef", "Pork", "Fish", "Turkey"],
    "Grains": ["Rice", "Beans"],
    "Condiments": ["Ketchup", "Mustard", "Sauce"],
    "frozen": {"Pizza", "Ice Cream"},
    "Ready-to-eat": {"Leftovers", "Salad"},
    "bread": {"Bread", "Bagels"},
    "drinks": {"Orange-juice", "Lemonade"}
}

food_items = {}

#adding in their food items
st.subheader("What kind of food do you put in your Fridge?")

#get user input for each food item
for category, items in food_sections.items():
    with st.expander(category):
        for item in items:
            quantity = st.number_input(item, min_value=0, step=1, value=0, key=item)
            if quantity > 0:
                food_items[item] = quantity

st.divider()



# Creating the the fidge image with assorted shelves
def create_fridge_image(sorted_food):
    image_folder = Path(__file__).parent / "images"

    fridge = Image.open(
        image_folder / "Fridge_Freezer.jpg"
    ).convert("RGBA")

    fridge = fridge.resize((600, 800))

    positions = {
        "top_shelf": (200, 85),
        "middle_shelf": (200, 150),
        "bottom_shelf": (200, 290),
        "drawer": (200, 375),
        "freezer": (150, 50),
        "door": (450, 300)
    }

    for section, foods in sorted_food.items():
        if section not in positions:
            continue

        x, y = positions[section]

        for food in foods:
            food_path = image_folder / f"{food}.png"

            if not food_path.exists():
                continue

            food_image = Image.open(food_path).convert("RGBA")
            food_image.thumbnail((80, 80))

            fridge.alpha_composite(food_image, (x, y))

            x += 60

    return fridge

    

    



# Creating a button to incorporate the back end sorting method
if st.button("Sort Your Food"):
    sorted_food = sort_food(food_items, Fridge_Layout)


    st.subheader("Your sorted Items")

    fridge_image = create_fridge_image(sorted_food)

    st.image(fridge_image, width = 500)


    #st.write(sorted_food)
    #for section, foods in sorted_food.items():
        #st.subheader(section)

    # fridge_image = Image.open("images/Fridge_Freezer.jpg").convert("RGBA")

    # for section, foods in sorted_food.items():
    #     for food in foods:
    #         if food in food_images:
    #             this_image = Image.open(food_images[food]).convert("RGBA")
    #             this_image = this_image.resize((75, 100))

    #             fridge_image.paste(this_image, (150, 200), this_image)
    # st.image(fridge_image, width = 500)

    




