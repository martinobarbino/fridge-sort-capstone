# food_pdf.py
# The downloadable sorting guide.
# Page 1 is the sorting key, shrunk onto a letter page.
# If the user picked food, the next pages list it the way the key does:
# a shelf heading, then a small picture and a short note for each food.

import io
import os
from collections import deque
import pymupdf
from pathlib import Path
from PIL import Image
from data import food_images
from sorting_method import sort_food


# sorting key from Carly. the original page is huge, so we shrink it to letter
sorting_key_path = Path(__file__).parent / "documents" / "fridge_sorting_key.pdf"
letter_width = 612
letter_height = 792

# shelf name we print on the pdf, same style as the key headers
section_names = {
    "top_shelf": "Top Shelf",
    "middle_shelf": "Middle Shelf",
    "bottom_shelf": "Bottom Shelf",
    "drawer": "Crisper Drawer",
    "freezer": "Freezer",
    "door": "Door",
    "pantry": "Countertop or Pantry",
    "misc": "Misc",
}

# purple from the sorting key title
key_purple = (128 / 255, 66 / 255, 185 / 255)
thumb_size = 30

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


# to do
# split on spaces so the line stays inside the width we were given
# if one word is still too wide, break that word up
def wrapText(text, font_name, font_size, max_width):
    if not text or max_width <= 0:
        return [""]

    words = str(text).split()
    if not words:
        return [""]

    lines = []
    current_line = ""

    def tooWide(sample):
        length = pymupdf.get_text_length(sample, fontname=font_name, fontsize=font_size)
        # a hair over the column is better than chopping one letter onto the next line
        return length > max_width + 1.5

    for word in words:
        # a single huge word still has to stay inside the column
        pieces = [word]
        if tooWide(word):
            pieces = []
            start = 0
            while start < len(word):
                end = start + 1
                while end < len(word) and not tooWide(word[start:end + 1]):
                    end += 1
                pieces.append(word[start:end])
                start = end

        for piece in pieces:
            if current_line == "":
                trial_line = piece
            else:
                trial_line = current_line + " " + piece

            if not tooWide(trial_line):
                current_line = trial_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = piece

    if current_line:
        lines.append(current_line)
    if not lines:
        lines.append("")
    return lines


# to do
# skip anything that is not a name plus a quantity
# drop blanks and zeros so the pdf is not full of empty rows
def keepRealFoods(food_items):
    picked = {}
    if not isinstance(food_items, dict):
        return picked

    for food_name, raw_quantity in food_items.items():
        clean_name = str(food_name).strip()
        if not clean_name:
            continue
        # bool is an int in python, and it is not a quantity
        if isinstance(raw_quantity, bool):
            continue
        try:
            quantity = int(raw_quantity)
        except (TypeError, ValueError):
            continue
        if quantity > 0:
            picked[clean_name] = quantity
    return picked


# pictures get reused every rerun, no need to shrink them again
shrunk_pictures = {}


# to do
# shrink the photo
# clear the empty margin, but do not eat white food like milk or eggs
# crop down to what is left
def trimPicture(picture):
    picture = picture.convert("RGBA")
    picture.thumbnail((400, 400))
    width, height = picture.size
    pixels = picture.load()

    def isBlank(x, y):
        red, green, blue, alpha = pixels[x, y]
        if alpha < 12:
            return True
        # white, light gray, and the warm white behind a few photos
        if min(red, green, blue) >= 232 and max(red, green, blue) - min(red, green, blue) <= 20:
            return True
        return False

    # only clear blank pixels that touch the edge, so a white egg or milk stays
    seen = bytearray(width * height)
    edge = deque()
    for x in range(width):
        edge.append((x, 0))
        edge.append((x, height - 1))
    for y in range(height):
        edge.append((0, y))
        edge.append((width - 1, y))

    while edge:
        x, y = edge.popleft()
        if x < 0 or y < 0 or x >= width or y >= height:
            continue
        spot = y * width + x
        if seen[spot] or not isBlank(x, y):
            continue
        seen[spot] = 1
        pixels[x, y] = (255, 255, 255, 0)
        edge.append((x + 1, y))
        edge.append((x - 1, y))
        edge.append((x, y + 1))
        edge.append((x, y - 1))

    box = picture.getchannel("A").getbbox()
    if box:
        picture = picture.crop(box)
    picture.thumbnail((72, 72))
    return picture


# to do
# match the file's real name. on a mac, apple.png and Apple.png look like the same file
def findFoodFile(file_name):
    folder = Path(__file__).parent / "images"
    try:
        saved_names = os.listdir(folder)
    except OSError:
        return None
    for saved_name in saved_names:
        if saved_name == file_name:
            return folder / saved_name
    return None


# to do
# one picture per food. quantity does not add another copy
# Hot Dog and Hotdog share a picture
# if the file is bad, skip the picture and still print the name
def foodPicture(name):
    path = findFoodFile(f"{name}.png")
    # "Hot Dog" and "Hotdog" are the same picture, two spellings in the layout
    if path is None and name == "Hot Dog":
        path = findFoodFile("Hotdog.png")
    if path is None:
        listed = food_images.get(name)
        if listed:
            path = findFoodFile(Path(listed).name)
    if path is None:
        return None

    cached = shrunk_pictures.get(str(path))
    if cached:
        return cached

    try:
        picture = trimPicture(Image.open(path))
        buffer = io.BytesIO()
        picture.save(buffer, format="PNG")
        data = buffer.getvalue()
    except OSError:
        return None

    shrunk_pictures[str(path)] = data
    return data


# to do
# use the sentence we wrote for that food
# misc names get the fallback line, everything else can just use the shelf blurb
def noteForFood(food_name, shelf_name):
    note = food_notes.get(food_name)
    if note:
        return note
    if shelf_name == "misc":
        return "No set spot for this one yet, so it stays in misc."
    return ""


# to do
# new letter page, title styled like the sorting key
# shelf heading, then the foods in two columns
# picture on the left, name and note on the right
def addExplanationPages(doc, food_items):
    sorted_bins = sort_food(food_items)
    page = doc.new_page(width=letter_width, height=letter_height)
    cursor_y = 46
    page_bottom = 750
    left_margin = 36
    column_gap = 16
    column_width = (letter_width - left_margin * 2 - column_gap) / 2
    note_width = column_width - thumb_size - 6

    def startNewPage():
        nonlocal page, cursor_y
        page = doc.new_page(width=letter_width, height=letter_height)
        cursor_y = 46

    def drawCentered(text, font_name, font_size, max_width):
        nonlocal cursor_y
        for line in wrapText(text, font_name, font_size, max_width):
            line_width = pymupdf.get_text_length(line, fontname=font_name, fontsize=font_size)
            page.insert_text(
                ((letter_width - line_width) / 2, cursor_y),
                line,
                fontsize=font_size,
                fontname=font_name,
                color=key_purple,
            )
            cursor_y += font_size + 3

    def underlineLastLine(text, font_name, font_size):
        line_width = pymupdf.get_text_length(text, fontname=font_name, fontsize=font_size)
        x0 = (letter_width - line_width) / 2
        page.draw_line(
            (x0, cursor_y - 2),
            (x0 + line_width, cursor_y - 2),
            color=key_purple,
            width=1.3,
        )

    # name can be long when someone types a misc item. keep it in the column.
    def labelLines(food_name, quantity, note):
        name_lines = wrapText(f"{food_name} ({quantity})", "hebo", 11, note_width)
        if len(name_lines) > 3:
            last_line = name_lines[2].rstrip()
            while last_line and pymupdf.get_text_length(
                last_line + "...", fontname="hebo", fontsize=11
            ) > note_width:
                last_line = last_line[:-1].rstrip()
            name_lines = name_lines[:2] + [(last_line + "...") if last_line else "..."]
        note_lines = wrapText(note, "helv", 9, note_width) if note else []
        if note_lines == [""]:
            note_lines = []
        return name_lines, note_lines

    def rowHeight(food_name, quantity, note):
        name_lines, note_lines = labelLines(food_name, quantity, note)
        extra_name_lines = max(0, len(name_lines) - 1) * 13
        text_height = 16 + extra_name_lines + len(note_lines) * 11
        return max(thumb_size, text_height)

    # picture on the left, name and note on the right
    def drawFood(x, top, food_name, quantity, note):
        picture = foodPicture(food_name)
        if picture:
            page.insert_image(
                pymupdf.Rect(x, top, x + thumb_size, top + thumb_size),
                stream=picture,
                keep_proportion=True,
            )
        text_x = x + thumb_size + 6
        name_lines, note_lines = labelLines(food_name, quantity, note)
        line_y = top + 11
        for name_line in name_lines:
            page.insert_text(
                (text_x, line_y),
                name_line,
                fontsize=11,
                fontname="hebo",
                color=key_purple,
            )
            line_y += 13
        # notes used to start 13pt under a one-line name. keep that.
        if len(name_lines) <= 1:
            line_y = top + 24
        for note_line in note_lines:
            page.insert_text(
                (text_x, line_y),
                note_line,
                fontsize=9,
                fontname="helv",
                color=key_purple,
            )
            line_y += 11

    food_count = len(food_items)
    if food_count == 1:
        intro = "You added 1 food. The first page is the sorting key."
    else:
        intro = f"You added {food_count} foods. The first page is the sorting key."

    drawCentered("Your Sorted Food", "hebo", 22, 480)
    underlineLastLine("Your Sorted Food", "hebo", 22)
    cursor_y += 16
    drawCentered(intro, "helv", 11, 480)
    cursor_y += 12

    for shelf_name, foods_on_shelf in sorted_bins.items():
        if not foods_on_shelf:
            continue

        heading = section_names.get(shelf_name, shelf_name)
        reason = section_reasons.get(shelf_name, "")
        reason_lines = wrapText(reason, "helv", 9, 500) if reason else []
        if reason_lines == [""]:
            reason_lines = []
        # same steps drawCentered takes, so the heading is not left alone at the bottom
        header_height = (13 + 3) + 8 + len(reason_lines) * (9 + 3) + 8
        first_name = foods_on_shelf[0]
        first_qty = food_items.get(first_name, 1)
        first_height = rowHeight(
            first_name, first_qty, noteForFood(first_name, shelf_name)
        )
        # don't start a new page if we are already at the top, or a tall row would loop
        if cursor_y > 60 and cursor_y + header_height + first_height > page_bottom:
            startNewPage()

        drawCentered(heading, "hebo", 13, 480)
        underlineLastLine(heading, "hebo", 13)
        cursor_y += 8
        if reason:
            drawCentered(reason, "helv", 9, 500)
        cursor_y += 8

        food_index = 0
        while food_index < len(foods_on_shelf):
            left_name = foods_on_shelf[food_index]
            right_side = food_index + 1
            if right_side < len(foods_on_shelf):
                right_name = foods_on_shelf[right_side]
            else:
                right_name = None
            left_note = noteForFood(left_name, shelf_name)
            right_note = noteForFood(right_name, shelf_name) if right_name else ""
            left_qty = food_items.get(left_name, 1)
            height = rowHeight(left_name, left_qty, left_note)
            if right_name:
                right_qty = food_items.get(right_name, 1)
                height = max(height, rowHeight(right_name, right_qty, right_note))
            if cursor_y > 60 and cursor_y + height > page_bottom:
                startNewPage()

            drawFood(left_margin, cursor_y, left_name, food_items.get(left_name, 1), left_note)
            if right_name:
                drawFood(
                    left_margin + column_width + column_gap,
                    cursor_y,
                    right_name,
                    food_items.get(right_name, 1),
                    right_note,
                )
            cursor_y += height + 8
            food_index += 2

        cursor_y += 8


# to do
# put the sorting key on page 1, even when nothing was picked
# add the food list only if they actually picked something
# missing key file means the page shows "PDF unavailable"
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
