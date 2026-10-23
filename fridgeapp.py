import streamlit as st
from fridgestyle import show_fridge

st.set_page_config(page_title="Fridge Sorter")

st.markdown("<h1 style='text-align: center; color: white;'>Fridge Sorter</h1>", unsafe_allow_html=True)

page = st.sidebar.selectbox("Go to", ["Your Fridge Items", "Your Fridge" ])

food_sections = {
    "Fruits": ["Apples", "Bananas", "Oranges", "Grapes", "Berries", "Pineapple", "Mango", "Peach", "Plum", "Watermelon"],
    "Vegetables": ["Carrots", "Broccoli", "Onions", "Spinach", "Lettuce", "Tomatoes", "Cucumbers", "Peppers", "Zucchini", "Cauliflower"],
    "Dairy": ["Milk", "Cheese", "Yogurt", "Butter", "Cream"],
    "Proteins": ["Chicken", "Beef", "Pork", "Fish", "Eggs", "Tofu", "Turkey"],
    "Grains": ["Rice", "Beans", "Pasta", "Bread", "Quinoa", "Oats"],
}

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
else:
    show_fridge()
    