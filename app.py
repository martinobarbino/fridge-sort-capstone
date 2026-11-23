import streamlit as st
from sorting_method import sortFood
from PIL import Image
from pathlib import Path
from setup import getSelectedImagePath, showFridge, showPantry
from data import foodImages, foodSections
from style import styles

#Title page
styles()


#current state of the food items and fridge
if "foodItems" not in st.session_state:
    st.session_state.foodItems = {}
if "showSortedFridge" not in st.session_state:
    st.session_state.show_sorted_fridge = False


#saving food item quantities
def saveFoodItem(item):
    quantity = st.session_state[f"food{item}"]
    if quantity > 0:
        st.session_state.foodItems[item] = quantity
    else:
        st.session_state.foodItems.pop(item, None)
    st.session_state.show_sorted_fridge = False


# Creating the the fidge image with assorted shelves

def createFridgeImage(sortedFood):
    imageFolder = Path(__file__).parent / "images"
    selectedFridgeImage = getSelectedImagePath()

    if selectedFridgeImage.isFile():
        fridge = Image.open(selectedFridgeImage).convert("RGBA")
    else:
        fridge = Image.open(
            imageFolder / "Fridge_Freezer.jpg"
        ).convert("RGBA")

    fridge = fridge.resize((600, 800))

    #spots for the food on each fridge
    fridgeType = st.session_state.get("fridge_type", "Mini Fridge")
    if fridgeType == "Mini Fridge":
        positions = {
            "top_shelf": (80, 225),
            "middle_shelf": (80, 325),
            "bottom_shelf": (80, 415),
            "drawer": (80, 545),
            "door": (395, 155),
        }
    elif fridgeType == "Mini Fridge with Freezer":
        positions = {
            "top_shelf": (50, 230),
            "middle_shelf": (50, 310),
            "bottom_shelf": (50, 450),
            "drawer": (50, 630),
            "freezer": (105, 125),
            "door": (365, 140),
        }
    else:
        positions = {
            "top_shelf": (200, 85),
            "middle_shelf": (200, 150),
            "bottom_shelf": (200, 290),
            "drawer": (200, 375),
            "freezer": (200, 500),
            "door": (100, 100),
        }

    # Make image names case-insensitive
    imageLookup = {
        name.strip().casefold(): path
        for name, path in foodImages.items()
    }

    for section, foods in sortedFood.items():

        if section not in positions:
            continue

        x, y = positions[section]

        for food in foods:
            foodName = food.strip().casefold()

            imagePath = imageLookup.get(foodName)


            foodPath = imageFolder / Path(imagePath).name


            foodImage = Image.open(foodPath).convert("RGBA")
            foodImage.thumbnail((80, 80))

            fridge.alpha_composite(foodImage, (x, y))

            if section == "door":
                #minis only have the door on the right
                if fridgeType == "Standard Fridge" and y > 260:
                    y = 100
                    x = 400
                else:
                    y += 50
                    if fridgeType != "Standard Fridge":
                        y += 40
                        if y > 540:
                            y = 540
            else:
                x += 60

    return fridge

# Create pantry image next to fridge image
def createPantryImage(sortedFoods):
    #get the pantry image
    imageFolder = Path(__file__).parent / "images"
    
    pantry = Image.open(imageFolder / "Pantry.png"
    ).convert("RGBA")

    pantry = pantry.resize((600, 800))

    #create image base x and y to start placing images
    x = 150
    y = 120

    #image lookup to get specific image from "images"
    imageLookup = {
        name.strip().casefold(): path
        for name, path in foodImages.items()
    }

    #get only pantry items
    pantryFood = sortedFood.get("pantry", [])

    #loop through food specificly in the "pantry section of the sorted food"
    for food in pantryFood:
        imagePath = imageLookup.get(food.strip().casefold())

        foodPath = imageFolder / Path(imagePath).name

        foodImage = Image.open(foodPath).convert("RGBA")
        foodImage.thumbnail((80, 80))

        pantry.alpha_composite(foodImage, (x, y))
        if x > 350:
            y += 200
            x = 150
        else :
            x += 70
    #place those specified foods into the pantry image

    #return final pantry image
    return pantry


#button actions and style for preview, sort, and clear
sortedFood = sortFood(
    st.session_state.foodItems if st.session_state.showSortedFridge else {}
)


# Placeing the images of the fridge and pantr next to each other
fridgeColumn, pantryColumn = st.columns(
    [1, 1],
    gap="small"
)

# Display fridge on the left
with fridgeColumn:
    showFridge(createFridgeImage(sortedFood))

# Display pantry on the right
with pantryColumn:
    showPantry(createPantryImage(sortedFood))

previewColumn, sortColumn, clearColumn = st.columns(3)
previewClicked = previewColumn.button("Preview Items", use_container_width=True)
sort_clicked = sortColumn.button("Sort Your Food", use_container_width=True)
clear_clicked = clearColumn.button("Clear Items", use_container_width=True)


if previewClicked:
    st.subheader("Your Items")
    if st.session_state.foodItems:
        itemColumns = st.columns(4)
        for index, (item, quantity) in enumerate(st.session_state.foodItems.items()):
            with itemColumns[index % len(itemColumns)]:
                st.markdown(f"**{item}**  \n{quantity}")

if sortClicked:
    st.session_state.showSortedFridge = True
    st.rerun()

if clear_clicked:
    st.session_state.foodItems.clear()
    st.session_state.showSortedFridge = False
    for items in foodSections.values():
        for item in items:
            st.session_state[f"food{item}"] = 0
    st.rerun()



st.divider()



#adding in their food items
st.subheader("What kind of food do you put in your Fridge?")
foodSearch = st.text_input("Search foods", placeholder="Search here",)
search_term = foodSearch.strip().casefold()

#search filter
visible_sections = {}
for category, items in foodSections.items():
    if not search_term or search_term in category.casefold():
        visible_sections[category] = items
    else:
        matching_items = [
            item for item in items if search_term in item.casefold()
        ]
        if matching_items:
            visible_sections[category] = matching_items

if visible_sections:
    category_columns = st.columns(5)
    for index, (category, items) in enumerate(visible_sections.items()):
        with category_columns[index % len(category_columns)].expander(category):
            for item in items:
                st.number_input(item, min_value=0, step=1, value=st.session_state.foodItems.get(item, 0),
                    key=f"food_{item}", on_change=saveFoodItem, args=(item,),
                )


#if no matching items are found in the search, adds to misc
elif search_term:
    st.info(
        f'Could not find "{food_search.strip()}". Add it as a Misc item:'
    )
    with st.form("search_misc_item_form", clear_on_submit=True):
        misc_quantity = st.number_input(
            "Quantity", min_value=1, step=1, value=1
        )
        add_search_misc_item = st.form_submit_button(
            f"Add {food_search.strip()} to Misc"
        )

    if add_search_misc_item:
        misc_name = food_search.strip()
        st.session_state.foodItems[misc_name] = (
            st.session_state.foodItems.get(misc_name, 0) + misc_quantity
        )
        st.session_state.show_sorted_fridge = False
        st.success(f"Added {misc_name} to Misc.")



#adding misc items section
with st.expander("Misc"):
    with st.form("misc_item_form", clear_on_submit=True):
        name_column, quantity_column, button_column = st.columns([3, 1, 1])
        misc_name = name_column.text_input(
            "Item name", placeholder="Item name", label_visibility="collapsed"
        )
        misc_quantity = quantity_column.number_input(
            "Quantity", min_value=0, step=1, value=0, label_visibility="collapsed",
        )
        add_item = button_column.form_submit_button("Add item")

    if add_item:
        misc_name = misc_name.strip()
        if not misc_name:
            st.warning("Enter an item name before adding it.")
        elif misc_quantity == 0:
            st.warning("Quantity must be greater than 0.")
        else:
            st.session_state.foodItems[misc_name] = (
                st.session_state.foodItems.get(misc_name, 0) + misc_quantity
            )
            st.session_state.show_sorted_fridge = False


    

    
