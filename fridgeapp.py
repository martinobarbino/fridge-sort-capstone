import streamlit as st
from fridgestyle import show_fridge
from PIL import Image
from fridge_sort_methods import Fridge_Layout, sort_food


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

page = st.sidebar.selectbox("Go to", ["Your Fridge Items", "Your Fridge" ])

food_sections = {
    "Fruits": ["Apples", "Bananas", "Oranges", "Grapes", "Berries", "Pineapple", "Mango", "Peach", "Plum", "Watermelon"],
    "Vegetables": ["Carrots", "Broccoli", "Onions", "Spinach", "Lettuce", "Tomatoes", "Cucumbers", "Peppers", "Zucchini", "Cauliflower"],
    "Dairy": ["Milk", "Cheese", "Yogurt", "Butter", "Cream"],
    "Proteins": ["Chicken", "Beef", "Pork", "Fish", "Eggs", "Tofu", "Turkey"],
    "Grains": ["Rice", "Beans", "Pasta", "Bread", "Quinoa", "Oats"],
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
st.title("This is your Fridge")
st.image("images/Fridge_Freezer.jpg", width = 500)

if "food_items" not in st.session_state:
    st.session_state.food_items = {}

def save_food_item(item):
    quantity = st.session_state[f"food_{item}"]
    if quantity > 0:
        st.session_state.food_items[item] = quantity
    else:
        st.session_state.food_items.pop(item, None)


if page == "Your Fridge Items":
    for category, items in food_sections.items():
        with st.expander(category):
            for item in items:
                st.number_input(
                    item,
                    min_value=0,
                    step=1,
                    value=st.session_state.food_items.get(item, 0),
                    key=f"food_{item}",
                    on_change=save_food_item,
                    args=(item,),
                )

    with st.expander("Misc"):
        with st.form("misc_item_form", clear_on_submit=True):
            name_column, quantity_column, button_column = st.columns([3, 1, 1])
            misc_name = name_column.text_input(
                "Item name", placeholder="Item name", label_visibility="collapsed"
            )
            misc_quantity = quantity_column.number_input(
                "Quantity",
                min_value=0,
                step=1,
                value=0,
                label_visibility="collapsed",
            )
            add_item = button_column.form_submit_button("Add item")

        if add_item:
            misc_name = misc_name.strip()
            if not misc_name:
                st.warning("Enter an item name before adding it.")
            elif misc_quantity == 0:
                st.warning("Quantity must be greater than 0.")
            else:
                st.session_state.food_items[misc_name] = (
                    st.session_state.food_items.get(misc_name, 0) + misc_quantity
                )

    st.divider()
    if st.button("Preview Items"):
        st.subheader("Your Items")
        for item, quantity in st.session_state.food_items.items():
            st.write(f"**{item}:** {quantity}")

    fridge_image = Image.open("images/Fridge_Freezer.jpg").convert("RGBA")
    # Creating a button to incorporate the back end sorting method
    if st.button("Sort Your Food"):
        sorted_food = sort_food(food_items, Fridge_Layout)


    st.subheader("Your sorted Items")
    #st.write(sorted_food)
    #for section, foods in sorted_food.items():
        #st.subheader(section)

    fridge_image = Image.open("images/Fridge_Freezer.jpg").convert("RGBA")

    for section, foods in sorted_food.items():
        for food in foods:
            if food in food_images:
                this_image = Image.open(food_images[food]).convert("RGBA")
                this_image = this_image.resize((75, 100))

                fridge_image.paste(this_image, (150, 200), this_image)
    st.image(fridge_image, width = 500)
else:
    show_fridge()
    