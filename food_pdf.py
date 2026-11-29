# builds the pdf the user downloads
# page 1 is the sorting key. if they picked food, the next pages say where it goes

import pymupdf
from pathlib import Path
from sorting_method import sort_food


# sorting key from Carly. the original page is huge, so we shrink it to letter
sorting_key_path = Path(__file__).parent / "documents" / "fridge_sorting_key.pdf"
letter_width = 612
letter_height = 792

# shelf name we print on the pdf
section_names = {
    "top_shelf": "Top shelf",
    "middle_shelf": "Middle shelf",
    "bottom_shelf": "Bottom shelf",
    "drawer": "Crisper drawer",
    "freezer": "Freezer",
    "door": "Door",
    "pantry": "Countertop or pantry",
    "misc": "Misc",
}

# why that part of the fridge is used
section_reasons = {
    "top_shelf": (
        "This is the most even temperature in the fridge. "
        "Ready-to-eat food and some dairy do fine here."
    ),
    "middle_shelf": (
        "Still fridge-cold, just not the coldest shelf. "
        "Cooked food sits here, along with a whole watermelon."
    ),
    "bottom_shelf": (
        "Coldest part of the fridge. Milk, eggs, and raw meat "
        "stay down here so they do not warm up."
    ),
    "drawer": (
        "Fruit and leafy greens last longer in the drawer. "
        "Citrus should be in an open container, not sealed shut."
    ),
    "freezer": (
        "Frozen food stays in here. If it thaws on the counter "
        "it usually ends up getting thrown out."
    ),
    "door": (
        "The door is the warmest spot, and it warms up every time "
        "someone opens the fridge. Condiments and drinks can handle that. "
        "Milk and eggs cannot."
    ),
    "pantry": (
        "These keep better on the counter or in a cupboard "
        "than they do in the fridge."
    ),
    "misc": "This name is not on the sorting key, so it does not have a set spot yet.",
}

# extra note for foods we already know. missing names just use the shelf reason
food_notes = {
    "Cheese": "Cheese likes a steady temperature, so the top shelf is a better fit than the door.",
    "Butter": "Butter does not need to be as cold as milk. The top shelf is enough.",
    "Yogurt": "Yogurt is ready to eat. Up top it stays at an even temperature and is easy to find.",
    "Leftovers": "Leftovers go up top so they stay in sight and actually get eaten.",
    "Salad": "A salad that is already made should sit on the top shelf, not buried in the drawer.",
    "Hot Dog": "Hot dogs are cooked already, so they do not belong with the raw meat.",
    "Watermelon": (
        "A whole watermelon can sit in the middle of the fridge. "
        "Once it is cut, keep it in a bowl."
    ),
    "Chicken": (
        "This spot is for cooked chicken. Raw chicken is separate, "
        "on the bottom shelf, so it cannot drip."
    ),
    "Burger": "A cooked burger can stay on the middle shelf with the other cooked meat.",
    "Turkey": "Cooked turkey stays in the main part of the fridge, not down with the raw meat.",
    "Fish": "Cooked fish can sit on the middle shelf. Raw fish needs the colder bottom shelf.",
    "Hotdog": "Already cooked, so it stays off the bottom shelf.",
    "Pork": "Pork needs the colder bottom shelf.",
    "Bacon": "Bacon stays colder on the bottom shelf.",
    "Eggs": "Eggs belong in the coldest part of the fridge. The door is too warm for them.",
    "Milk": "Milk needs the coldest spot, which is the bottom shelf, not the door.",
    "Raw Chicken": "Raw chicken stays on the bottom so juices cannot drip onto food you eat as-is.",
    "Raw Fish": (
        "Raw fish goes on the bottom shelf. If you are not cooking it soon, "
        "freeze it in an airtight container."
    ),
    "Raw Turkey": "Same idea as the other raw meat: bottom shelf, away from ready-to-eat food.",
    "Ground Beef": (
        "Ground beef is raw, so it goes on the bottom shelf. "
        "It can also be frozen airtight."
    ),
    "Orange": "Keep oranges in an open container. Citrus should not be sealed airtight.",
    "Apple": "Apples keep longer in the drawer than they do on an open shelf.",
    "Carrot": "Carrots like the humid drawer.",
    "Lettuce": "Lettuce wilts if the shelf is too warm and dry, so the drawer is a better spot.",
    "Spinach": "Spinach stays fresher in the drawer.",
    "Grapes": "Grapes go in the drawer so they do not dry out.",
    "Lemon": "Lemons go in the fridge in an open container. Do not seal them airtight.",
    "Pizza": "Leave it in the freezer until you are ready to bake it.",
    "Ice Cream": "If this leaves the freezer it melts, and then it gets thrown away.",
    "Ketchup": "Ketchup is fine in the door. The temperature swing does not bother it.",
    "Mustard": "Mustard can live in the door with the ketchup.",
    "Orange-juice": "Juice is ok in the door. Keep the cap on.",
    "Lemonade": "Lemonade goes in the door with the other drinks.",
    "Beans": "Dry beans do not need the fridge. The pantry is enough.",
    "Rice": "Keep rice dry, in the pantry.",
    "Bread": (
        "Bread can sit on the counter. If it will not be eaten soon, "
        "an airtight bag in the freezer works too."
    ),
    "Banana": (
        "Leave bananas on the counter. They give off ethylene gas, "
        "which makes nearby food ripen faster."
    ),
    "Tomato": (
        "Tomatoes taste better on the counter. After they are cut, "
        "move them to the fridge in a container."
    ),
    "Garlic": "Garlic wants a cool dark place, not the fridge. It also gives off ethylene gas.",
    "Bagels": "Bagels keep in the pantry with the bread. Freeze them if they will sit for a while.",
}


# split a sentence into lines that fit the page width
def wrapText(text, font_name, font_size, max_width):
    if not text:
        return [""]

    words = str(text).split()
    lines = []
    current_line = ""

    for word in words:
        if current_line == "":
            trial_line = word
        else:
            trial_line = current_line + " " + word

        line_width = pymupdf.get_text_length(
            trial_line, fontname=font_name, fontsize=font_size
        )
        if line_width <= max_width:
            current_line = trial_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = word

    if current_line:
        lines.append(current_line)
    if not lines:
        lines.append("")
    return lines


# skip blank names and quantities that are not above zero
def keepRealFoods(food_items):
    picked = {}
    if not isinstance(food_items, dict):
        return picked

    for food_name, raw_quantity in food_items.items():
        clean_name = str(food_name).strip()
        if not clean_name:
            continue
        try:
            quantity = int(raw_quantity)
        except (TypeError, ValueError):
            continue
        if quantity > 0:
            picked[clean_name] = quantity
    return picked


# write the user's list on new pages after the key
def addExplanationPages(doc, food_items):
    sorted_bins = sort_food(food_items)
    page = doc.new_page(width=letter_width, height=letter_height)
    cursor_y = 58
    text_width = 504
    purple = (81 / 255, 12 / 255, 118 / 255)
    ink = (0.22, 0.16, 0.27)

    def startNewPage():
        nonlocal page, cursor_y
        page = doc.new_page(width=letter_width, height=letter_height)
        cursor_y = 58

    # one paragraph. starts a new page if this one runs out of room
    def writeParagraph(text, font_size, font_name, color, indent=0, space_after=8):
        nonlocal cursor_y
        lines = wrapText(text, font_name, font_size, text_width - indent)
        line_height = font_size + 5

        for line in lines:
            if cursor_y + line_height > 748:
                startNewPage()
            page.insert_text(
                (54 + indent, cursor_y + font_size),
                line,
                fontsize=font_size,
                fontname=font_name,
                color=color,
            )
            cursor_y += line_height
        cursor_y += space_after

    food_count = len(food_items)
    if food_count == 1:
        intro = (
            "You added 1 food. The first page is the sorting key. "
            "This page is just your item, and why it goes where it does."
        )
    else:
        intro = (
            f"You added {food_count} foods. The first page is the sorting key. "
            "The rest of this file is your list, and why each one goes where it does."
        )

    writeParagraph("Your sorted food", 22, "hebo", purple, space_after=12)
    writeParagraph(intro, 12, "helv", ink, space_after=16)

    for shelf_name, foods_on_shelf in sorted_bins.items():
        if not foods_on_shelf:
            continue

        # don't leave a heading alone at the bottom
        if cursor_y > 680:
            startNewPage()

        heading = section_names.get(shelf_name, shelf_name)
        reason = section_reasons.get(shelf_name, "")
        writeParagraph(heading, 14, "hebo", purple, space_after=4)
        writeParagraph(reason, 11, "helv", ink, space_after=8)

        for food_name in foods_on_shelf:
            quantity = food_items.get(food_name, 1)
            note = food_notes.get(food_name)
            if note:
                line = f"{food_name} ({quantity}). {note}"
            elif shelf_name == "misc":
                line = (
                    f"{food_name} ({quantity}). "
                    "No set spot for this one yet, so it stays in misc."
                )
            else:
                line = f"{food_name} ({quantity})."
            writeParagraph(line, 11, "helv", ink, indent=14, space_after=6)

        cursor_y += 8


# key on a letter page. explanation pages only if they picked food
def buildFoodPdf(food_items):
    if not sorting_key_path.is_file():
        return None

    picked = keepRealFoods(food_items)

    source = pymupdf.open(sorting_key_path)
    doc = pymupdf.open()
    try:
        key_page = doc.new_page(width=letter_width, height=letter_height)
        key_page.show_pdf_page(key_page.rect, source, 0, keep_proportion=True)

        if picked:
            addExplanationPages(doc, picked)

        return doc.tobytes()
    finally:
        doc.close()
        source.close()
