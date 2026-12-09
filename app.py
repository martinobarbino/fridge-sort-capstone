import base64
from io import BytesIO
from pathlib import Path

import streamlit as st
from datetime import datetime
from sorting_method import sort_food
from PIL import Image, ImageDraw, ImageFont
from setup import get_selected_fridge_image_path, show_fridge, show_pantry
from data import food_images, food_sections, SHELF_LABELS, SHELF_DETAILS
from style import styles
from food_pdf import buildFridgePdf, buildSortingKeyPdf, keepRealFoods, numberedShelves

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


# x, y, width, height for each shelf. standard door is two boxes
def shelfBoxes(fridge_type):
    if fridge_type == "Mini Fridge":
        return {
            "top_shelf": [(78, 158, 268, 72)],
            "middle_shelf": [(78, 244, 268, 70)],
            "bottom_shelf": [(78, 346, 268, 74)],
            "drawer": [(78, 528, 268, 112)],
            "door": [(392, 162, 140, 460)],
        }
    if fridge_type == "Mini Fridge with Freezer":
        return {
            "freezer": [(58, 70, 255, 115)],
            "top_shelf": [(58, 214, 260, 78)],
            "middle_shelf": [(58, 300, 260, 78)],
            "bottom_shelf": [(58, 420, 260, 130)],
            "drawer": [(58, 590, 260, 120)],
            "door": [(368, 150, 155, 470)],
        }
    return {
        "top_shelf": [(188, 96, 232, 52)],
        "middle_shelf": [(188, 156, 232, 62)],
        "bottom_shelf": [(188, 224, 232, 58)],
        "drawer": [(188, 372, 232, 62)],
        "freezer": [(188, 498, 232, 150)],
        "door": [(94, 78, 84, 260), (436, 78, 90, 260)],
    }


def numberFont(size):
    for path in (
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ):
        if Path(path).is_file():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


# number circles on the photo
def stampShelfNumbers(fridge_image, shelves):
    image = fridge_image.convert("RGBA").copy()
    boxes = shelfBoxes(st.session_state.get("fridge_type", "Mini Fridge"))
    draw = ImageDraw.Draw(image)
    font = numberFont(22)
    radius = 16

    for shelf in shelves:
        rects = boxes.get(shelf["section"])
        if not rects:
            continue
        x, y, width, height = rects[0]
        cx = min(max(x + 4, radius + 2), image.width - radius - 2)
        cy = min(max(y + height // 2, radius + 2), image.height - radius - 2)
        draw.ellipse(
            (cx - radius, cy - radius, cx + radius, cy + radius),
            fill=(128, 66, 185, 255),
        )
        draw.text((cx, cy), str(shelf["number"]), font=font, fill="white", anchor="mm")
    return image


# squeeze the foods for one shelf into its box
def placeFoodsInBox(fridge, pictures, rect):
    x, y, width, height = rect
    count = len(pictures)
    if count == 0 or width < 8 or height < 8:
        return []

    gap = 4
    # door boxes are tall, so go down instead of across
    if height > width * 1.4:
        columns = 1
        rows = count
    else:
        columns = count
        rows = 1
        size = min(width, height)
        best = size
        for extra_row in range(2, min(count, 3) + 1):
            cols = (count + extra_row - 1) // extra_row
            trial = min(
                (width - gap * (cols - 1)) / cols,
                (height - gap * (extra_row - 1)) / extra_row,
            )
            if trial > best + 4:
                best = trial
                columns = cols
                rows = extra_row

    size = min(
        (width - gap * (columns - 1)) / columns,
        (height - gap * (rows - 1)) / max(rows, 1),
        84,
    )
    size = int(max(26, size))
    columns = max(1, min(count, int((width + gap) / (size + gap))))
    rows = (count + columns - 1) // columns
    while rows * size + gap * (rows - 1) > height and size > 26:
        size -= 2
        columns = max(1, min(count, int((width + gap) / (size + gap))))
        rows = (count + columns - 1) // columns

    block_w = columns * size + gap * (columns - 1)
    block_h = rows * size + gap * (rows - 1)
    start_x = x + max(0, (width - block_w) // 2)
    start_y = y + max(0, (height - block_h) // 2)

    placed = 0
    for picture in pictures:
        col = placed % columns
        row = placed // columns
        if row >= rows:
            break
        thumb = picture.copy()
        thumb.thumbnail((size, size))
        cell_x = start_x + col * (size + gap)
        cell_y = start_y + row * (size + gap)
        origin_x = int(cell_x + (size - thumb.width) // 2)
        origin_y = int(cell_y + (size - thumb.height) // 2)
        fridge.alpha_composite(thumb, (origin_x, origin_y))
        placed += 1
    return pictures[placed:]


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

    fridge_type = st.session_state.get("fridge_type", "Mini Fridge")
    boxes = shelfBoxes(fridge_type)

    # layout list says Hot Dog, the picture is Hotdog
    image_lookup = {
        name.strip().casefold(): path
        for name, path in food_images.items()
    }
    if "hotdog" in image_lookup:
        image_lookup.setdefault("hot dog", image_lookup["hotdog"])

    for section, foods in sorted_food.items():
        rects = boxes.get(section)
        if not rects or not foods:
            continue

        pictures = []
        for food in foods:
            image_path = image_lookup.get(food.strip().casefold())
            if not image_path:
                continue
            food_path = image_folder / Path(image_path).name
            if not food_path.is_file():
                continue
            with Image.open(food_path) as source:
                pictures.append(source.convert("RGBA"))

        # standard fridge splits the door left and right
        start = 0
        share = len(pictures) // len(rects)
        extra = len(pictures) % len(rects)
        for index, rect in enumerate(rects):
            take = share + (1 if index < extra else 0)
            placeFoodsInBox(fridge, pictures[start:start + take], rect)
            start += take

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
    pantry_food = sorted_foods.get("pantry", [])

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


# number circle on the pantry
def stampPantryNumber(pantry_image, shelves):
    pantry_shelf = None
    for shelf in shelves:
        if shelf["section"] == "pantry":
            pantry_shelf = shelf
            break
    if pantry_shelf is None:
        return pantry_image

    image = pantry_image.convert("RGBA").copy()
    draw = ImageDraw.Draw(image)
    font = numberFont(22)
    radius = 16
    cx, cy = 78, 168
    draw.ellipse(
        (cx - radius, cy - radius, cx + radius, cy + radius),
        fill=(128, 66, 185, 255),
    )
    draw.text((cx, cy), str(pantry_shelf["number"]), font=font, fill="white", anchor="mm")
    return image


# shelves on the photo get the first numbers
def numberForThisFridge(shelves):
    boxes = shelfBoxes(st.session_state.get("fridge_type", "Mini Fridge"))
    on_photo = []
    off_photo = []
    for shelf in shelves:
        if shelf["section"] in boxes:
            on_photo.append(shelf)
        else:
            off_photo.append(shelf)
    ordered = on_photo + off_photo
    for index, shelf in enumerate(ordered, start=1):
        shelf["number"] = index
    return ordered


# pdf uses the sorted fridge even if the screen is still on preview
def getFridgePdf():
    saved = st.session_state.food_items
    sorted_bins = sort_food(keepRealFoods(saved))
    shelves = numberForThisFridge(numberedShelves(saved))
    photo = stampShelfNumbers(create_fridge_image(sorted_bins), shelves)
    pantry = stampPantryNumber(create_pantry_image(sorted_bins), shelves)
    return buildFridgePdf(photo, pantry, shelves)


#button actions and style for preview, sort, and clear
sorted_food = sort_food(
    st.session_state.food_items if st.session_state.show_sorted_fridge else {}
)

#Creating the columns to display the fridge and pantry options
fridge_col, pantry_col, right_col = st.columns([1, 0.7, 1.3])

with fridge_col:
    with st.container(border=False, key="fridge_box"):
        show_fridge(create_fridge_image(sorted_food))

#Popover information for each food listed
if st.session_state.show_sorted_fridge:
    image_lookup = {
        name.strip().casefold(): path
        for name, path in food_images.items()
    }
    food_columns = st.columns(7, gap="small")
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

with pantry_col:
    st.markdown(
        "<div style='height: 90px;'></div>",
        unsafe_allow_html=True
    )
    with st.container(border=False, key="pantry_box"):
        show_pantry(create_pantry_image(sorted_food))



# downloads, not with preview / sort / clear
# fridge pdf stays off until something is saved
has_saved_food = bool(keepRealFoods(st.session_state.food_items))
fridge_pdf = getFridgePdf() if has_saved_food else None
sorting_key_pdf = buildSortingKeyPdf()
pdf_stamp = datetime.now().strftime("%b %d, %Y %I-%M %p")

if has_saved_food and fridge_pdf is None:
    st.warning("Fridge PDF unavailable")
else:
    st.download_button(
        "Download your fridge",
        data=fridge_pdf if has_saved_food else b"",
        file_name=f"My Fridge ({pdf_stamp}).pdf",
        mime="application/pdf",
        icon=":material/picture_as_pdf:",
        disabled=not has_saved_food,
        help=None if has_saved_food else "Add food to the fridge to download a guide",
        use_container_width=True,
        key="download_fridge",
    )

if sorting_key_pdf is None:
    st.warning("Sorting key PDF unavailable")
else:
    st.download_button(
        "Download sorting key",
        data=sorting_key_pdf,
        file_name=f"Sorting Key ({pdf_stamp}).pdf",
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

        Download your fridge as a PDF, or download the sorting key on its own.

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
        category_columns = st.columns(3)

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

