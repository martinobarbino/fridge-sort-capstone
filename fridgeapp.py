import streamlit as st

from fridge_sort_methods import sort_food, Fridge_Layout
from PIL import Image
from pathlib import Path

st.set_page_config(page_title="Fridge Sorter")


#######Style

####### Style

st.markdown(
    """
    <style>
    /* White Background */
    .stApp {
        background-color: white;
        color: #510C76;
    }

    /* Purple Navigation Bar */
    .top-navbar {
        background-color: #510C76;
        color: white;
        padding: 18px 35px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 16px;
        font-weight: 500;
    }

    /* Reduce Streamlit default spacing */
    .block-container {
        padding-top: 0rem;
        max-width: 100%;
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

    /* Make Food Labels Dark */
    div[data-testid="stWidgetLabel"],
    div[data-testid="stWidgetLabel"] p,
    div[data-testid="stNumberInput"] label,
    div[data-testid="stNumberInput"] label p {
        color: #510C76 !important;
    }

    /* Make Expander Headings Purple */
    div[data-testid="stExpander"] summary,
    div[data-testid="stExpander"] summary p {
        color: #510C76 !important;
    }

    /* General Text */
    .stMarkdown p {
        color: #510C76;
    }

    /* White Navigation Bar */
    .main-navbar {
        background-color: white;
        padding: 25px 35px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid #ddd;
    }

    .logo-text {
        color: #510C76;
        font-size: 24px;
        font-weight: bold;
    }

    .nav-links {
        display: flex;
        gap: 35px;
        color: #510C76;
        font-size: 17px;
        font-weight: 600;
    }

    /* Large Banner */
    .hero-banner {
        background-image:
            linear-gradient(
                90deg,
                rgba(81, 12, 118, 0.9) 0%,
                rgba(81, 12, 118, 0.65) 45%,
                rgba(81, 12, 118, 0) 100%
            );

        background-size: cover;
        background-position: center;
        height: 400px;
        display: flex;
        align-items: center;
        padding: 50px;
    }

    .hero-content h1 {
        color: white;
        font-size: 65px;
        font-weight: 400;
    }

    .hero-content p {
        color: white;
        font-size: 22px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

#CSS style
# Purple Navigation Bar
st.markdown(
    """
    <div class="top-navbar">
        <span>University of St. Thomas Sustainability</span>
        <span>Fridge Sort Application</span>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="main-navbar">
        <div class="logo-text">
            University of St. Thomas
        </div>
        <div class="nav-links">
            <a href = "https://www.stthomas.edu/about/sustainability/" target = "_blank">
                Sustainability
            </a>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="hero-banner">
        <div class="hero-content">
            <h1>Fridge Fridge, Sorting</h1>
            <p>Organize your fridge. Try and reduce food waste.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)



##################################




# Image dictionary to keep all the different food options
# food_images = {
#     "Milk": "images/Milk.png",
#     "Apple": "images/Apple.png",
#     "Banana": "images/Banana.png",
#     "Carrot": "images/Carrot.png",
#     "Lettuce": "images/Lettuce.png",
#     "Spinach": "images/Spinach.png",
#     "Grapes": "images/Grapes.png",
#     "Cheese": "images/Cheese.png",
#     "Yogurt": "images/Yogurt.png",
#     "Chicken": "images/Chicken.png",
#     "Beef": "images/Beef.png",
#     "Pork": "images/Pork.png",
#     "Fish": "images/Fish.png",
#     "Tukey": "images/Turkey.png",
#     "Rice": "images/Rice.png",
#     "Beans": "images/Beans.png",
#     "Ketchup": "images/Ketchup.png",
#     "Mustard": "images/Mustard.png",
#     "Pizza": "images/Pizza.png",
#     "Ice Cream": "images/Ice Cream.png",
#     "Leftovers": "images/Leftovers.png",
#     "Salad": "images/Salad.png",
#     "Bread": "images/Bread.png",
#     "Bagels": "images/Bagels.png",
#     "Orange-juice": "images/Orange-juice.png",
#     "Lemonade": "images/Lemonade.png"
# }


#making title and first image of their fridge
st.title("Fridge Friends Sorting")



#food catalog
food_sections = {
    "Produce": ["Apple", "Banana", "Carrot", "Lettuce", "Spinach", "Grapes"],
    "Dairy": ["Milk", "Cheese", "Yogurt"],
    "Meat": ["Chicken", "Beef", "Pork", "Fish", "Turkey"],
    "Grains": ["Rice", "Beans"],
    "Condiments": ["Ketchup", "Mustard"],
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
        "top_shelf": (200, 85), # done
        "middle_shelf": (200, 150), # done
        "bottom_shelf": (200, 290), # done
        "drawer": (200, 375), # done
        "freezer": (200, 500), 
        "door": (100, 100)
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

            if section == "door":
                y+= 80
            else:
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

    




