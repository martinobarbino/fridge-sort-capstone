import streamlit as st

st.set_page_config(page_title="Fridge Sorter")

#headers
st.markdown("<h1 style='text-align: center; color: white;'>Welcome to Fridge Sorter</h1>", unsafe_allow_html=True)


#food catalog
food_sections = {
    "Fruits": [],
    "Vegetables": ["Carrots", "Broccoli", "Onions"],
    "Dairy": ["Milk", "Cheese"],
    "Meat": ["Chicken", "Beef", "Pork"],
    "Grains": ["Rice", "Beans",],
}

food_items = {}

#get user input for each food item
for category, items in food_sections.items():
    with st.expander(category):
        for item in items:
            quantity = st.number_input(item, min_value=0, step=1, value=0, key=item)
            if quantity > 0:
                food_items[item] = quantity

st.divider()

#preview user's items
if st.button("Preview Items"):

    st.subheader("Your Items")

    for item, quantity in food_items.items():
        st.write(f"**{item}:** {quantity}")

