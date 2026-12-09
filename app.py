import base64
from io import BytesIO
from pathlib import Path

import streamlit as st
from datetime import datetime
from sorting_method import sort_food
from PIL import Image
from setup import get_selected_fridge_image_path, show_fridge, show_pantry
from data import food_images, food_sections, SHELF_LABELS, SHELF_DETAILS
from style import styles
from food_pdf import buildFoodPdf

#Title page
styles()


#current state of the food items and fridge
if "food_items" not in st.session_state:
    st.session_state.food_items = {}
if "show_sorted_fridge" not in st.session_state:
    st.session_state.show_sorted_fridge = False
if "show_preview" not in st.session_state:
    st.session_state.show_preview = False


#saving food item quantities
def saveFoodItem(item):
    quantity = st.session_state[f"food_{item}"]
    if quantity > 0:
        st.session_state.food_items[item] = quantity
    else:
        st.session_state.food_items.pop(item, None)

#Getting rid of food saved options
def clearFoodItems():
    st.session_state.food_items.clear()
    st.session_state.show_sorted_fridge = False
    for items in food_sections.values():
        for item in items:
            st.session_state[f"food_{item}"] = 0

# Sort the selected food
def sortFoodItems():
    st.session_state.show_sorted_fridge = True


# Return to the unsorted view
def previewFoodItems():
    st.session_state.show_sorted_fridge = False
    st.session_state.show_preview = True


@st.cache_data
def food_popover_image_label(image_path, food):
    with Image.open(image_path) as image:
        image = image.convert("RGBA")
        image.thumbnail((48, 48))
        buffer = BytesIO()
        image.save(buffer, format="PNG")

    image_data = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"![{food}](data:image/png;base64,{image_data}) {food}"


# Creating the the fidge image with assorted shelves

def create_fridge_image(sorted_food):
    image_folder = Path(__file__).parent / "images"
    selected_fridge_image = get_selected_fridge_image_path()

    if selected_fridge_image.is_file():
        fridge = Image.open(selected_fridge_image).convert("RGBA")
    else:
        fridge = Image.open(
            image_folder / "Fridge_Freezer.jpg"
        ).convert("RGBA")

    fridge = fridge.resize((600, 800))

    #spots for the food on each fridge
    fridge_type = st.session_state.get("fridge_type", "Mini Fridge")
    if fridge_type == "Mini Fridge":
        positions = {
            "top_shelf": (80, 225),
            "middle_shelf": (80, 325),
            "bottom_shelf": (80, 415),
            "drawer": (80, 545),
            "door": (395, 155),
        }
    elif fridge_type == "Mini Fridge with Freezer":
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
    image_lookup = {
        name.strip().casefold(): path
        for name, path in food_images.items()
    }

    for section, foods in sorted_food.items():

        if section not in positions:
            continue

        x, y = positions[section]

        for food in foods:
            food_name = food.strip().casefold()

            image_path = image_lookup.get(food_name)
            if not image_path:
                continue

            food_path = image_folder / Path(image_path).name


            food_image = Image.open(food_path).convert("RGBA")
            food_image.thumbnail((100, 100))

            fridge.alpha_composite(food_image, (x, y))

            if section == "door":
                #minis only have the door on the right
                if fridge_type == "Standard Fridge" and y > 260:
                    y = 100
                    x = 400
                else:
                    y += 50
                    if fridge_type != "Standard Fridge":
                        y += 40
                        if y > 540:
                            y = 540
            else:
                x += 60

    return fridge

# Create pantry image next to fridge image
def create_pantry_image(sorted_foods):
    #get the pantry image
    image_folder = Path(__file__).parent / "images"
    
    pantry = Image.open(image_folder / "Pantry.png"
    ).convert("RGBA")

    pantry = pantry.resize((600, 800))

    #create image base x and y to start placing images
    x = 150
    y = 120

    #image lookup to get specific image from "images"
    image_lookup = {
        name.strip().casefold(): path
        for name, path in food_images.items()
    }

    #get only pantry items
    pantry_food = sorted_food.get("pantry", [])

    #loop through food specificly in the "pantry section of the sorted food"
    for food in pantry_food:
        image_path = image_lookup.get(food.strip().casefold())
        if not image_path:
            continue

        food_path = image_folder / Path(image_path).name

        food_image = Image.open(food_path).convert("RGBA")
        food_image.thumbnail((150, 150))

        pantry.alpha_composite(food_image, (x, y))
        if x > 350:
            y += 200
            x = 150
        else :
            x += 70
    #place those specified foods into the pantry image

    #return final pantry image
    return pantry


# no food picked: just the key. otherwise the key is page 1 and their list follows
def getFoodOptionsPdf():
    return buildFoodPdf(st.session_state.food_items)


#button actions and style for preview, sort, and clear
sorted_food = sort_food(
    st.session_state.food_items if st.session_state.show_sorted_fridge else {}
)

#Creating the columns to display the fridge and pantry options
fridge_col, pantry_col, right_col = st.columns([1, 0.7, 1.3])

with fridge_col:
    with st.container(border=False, key="fridge_box"):
        show_fridge(create_fridge_image(sorted_food))

with pantry_col:
    st.markdown(
        "<div style='height: 90px;'></div>",
        unsafe_allow_html=True
    )
    with st.container(border=False, key="pantry_box"):
        show_pantry(create_pantry_image(sorted_food))



# Kept separate from preview / sort / clear. Right side, under those buttons.
food_options_pdf = getFoodOptionsPdf()
if food_options_pdf is None:
    st.warning("PDF unavailable")
else:
    st.download_button(
        "Download food options",
        data=food_options_pdf,
        file_name=datetime.now().strftime("Sorting Guide (%b %d, %Y %I-%M %p).pdf"),
        mime="application/pdf",
        icon=":material/picture_as_pdf:",
        use_container_width=True,
    )


with right_col:
    st.subheader("What kind of food do you put in your Fridge?")

        # How to use the application
    with st.popover("How to Use", icon=":material/help:"):
        st.subheader("How to Use the Fridge Friends Sorting")

        st.markdown("""
        **1. Choose Your Fridge**

        Select the refrigerator that best matches yours.

        **2. Select Your Food**

        Browse the food categories or use the search bar.
        Enter the quantity of each food item.

        **3. Preview Your Items**

        Click Preview Items to review your selected foods.

        **4. Sort Your Food**

        Click Sort Your Food to automatically organize
        your items into the fridge and pantry.

        **5. Learn About Food Storage**

        Click the food icons at the bottom of the page
        to learn why each item is stored in its location.

        **6. Download Your Guide**

        Download a PDF of the food sorting information.

        **7. Start Over**

        Click Clear Items to reset your food selections.
        """)

    #The three user input buttons on the top of the selections
    preview_column, sort_column, clear_column = st.columns(3)

    preview_column.button(
        "Preview Items",
        use_container_width=True,
        on_click=previewFoodItems
    )

    sort_column.button(
        "Sort Your Food",
        use_container_width=True,
        on_click=sortFoodItems
    )

    clear_column.button(
        "Clear Items",
        use_container_width=True,
        on_click=clearFoodItems
    )

    food_search = st.text_input("Search foods", placeholder="Search here")
    search_term = food_search.strip().casefold()

    # Search filter
    visible_sections = {}

    for category, items in food_sections.items():
        if not search_term or search_term in category.casefold():
            visible_sections[category] = items
        else:
            matching_items = [
                item for item in items
                if search_term in item.casefold()
            ]

            if matching_items:
                visible_sections[category] = matching_items

    # Display food categories in two columns
    if visible_sections:
        category_columns = st.columns(2)

        for index, (category, items) in enumerate(visible_sections.items()):
            with category_columns[index % len(category_columns)].expander(category):
                with st.container(height=150, border=False):
                    for item in items:
                        st.checkbox(
                            item,
                            value=st.session_state.food_items.get(item, 0) > 0,
                            key=f"food_{item}",
                            on_change=saveFoodItem,
                            args=(item,),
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
            st.session_state.food_items[misc_name] = (
                st.session_state.food_items.get(misc_name, 0) + misc_quantity
            )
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
                st.session_state.food_items[misc_name] = (
                    st.session_state.food_items.get(misc_name, 0) + misc_quantity
                )

    if st.session_state.show_preview:
        st.subheader("Your Items")

        if st.session_state.food_items:
            item_columns = st.columns(4)

            for index, (item, quantity) in enumerate(
                st.session_state.food_items.items()
            ):
                with item_columns[index % len(item_columns)]:
                    st.markdown(f"**{item}**  \n{quantity}")
        else:
            st.info("No food items selected.")
#Popover information for each food listed
if st.session_state.show_sorted_fridge:
    image_lookup = {
        name.strip().casefold(): path
        for name, path in food_images.items()
    }
    food_columns = st.columns(4, gap="small")
    image_index = 0

    for section, foods in sorted_food.items():
        reason, benefit = SHELF_DETAILS.get(section, SHELF_DETAILS["misc"])
        section_label = SHELF_LABELS.get(
            section,
            section.replace("_", " ").title(),
        )

        for food in foods:
            image_path = image_lookup.get(food.strip().casefold())
        for food in foods:
            image_path = image_lookup.get(food.strip().casefold())

            if image_path:
                image_path = Path(__file__).parent / image_path
                label = food_popover_image_label(str(image_path), food)
            else:
                label = food
            if image_path:
                image_path = Path(__file__).parent / image_path
                label = food_popover_image_label(str(image_path), food)
            else:
                label = food

            with food_columns[image_index % len(food_columns)].popover(
                label,
                help=f"Why {food} is stored in {section_label.lower()}",
            ):
                st.subheader(
                    f"Why is {food} stored in {section_label.lower()}?"
                )
                st.write(reason)
                st.divider()
                st.markdown(f"**Benefits**  \n{benefit}")

            image_index += 1
