# fridge pdf and the sorting key pdf
# the fridge guide is one letter page, photos on the left and shelf notes on the right

import io
import pymupdf
from pathlib import Path
from data import SHELF_DETAILS, SHELF_LABELS
from sorting_method import sort_food


sorting_key_path = Path(__file__).parent / "documents" / "fridge_sorting_key.pdf"
letter_width = 612
letter_height = 792

# purple from the sorting key
key_purple = (128 / 255, 66 / 255, 185 / 255)
ink = (0.22, 0.16, 0.28)

# top of the fridge down
SHELF_ORDER = (
    "top_shelf",
    "middle_shelf",
    "bottom_shelf",
    "drawer",
    "freezer",
    "door",
    "pantry",
    "misc",
)


# wraps a line so the notes stay inside the right column
# breaks on spaces, and chops a single word if it is still wider than the column
def wrapText(text, font_name, font_size, max_width):
    if not text or max_width <= 0:
        return []

    words = str(text).split()
    if not words:
        return []

    lines = []
    current_line = ""

    def tooWide(sample):
        length = pymupdf.get_text_length(sample, fontname=font_name, fontsize=font_size)
        return length > max_width + 1.5

    for word in words:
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
    return lines


# keeps foods the user actually added and drops blanks or a quantity of 0
# a checked box comes through as True, so that still counts as added
def keepRealFoods(food_items):
    picked = {}
    if not isinstance(food_items, dict):
        return picked

    for food_name, raw_quantity in food_items.items():
        clean_name = str(food_name).strip()
        if not clean_name:
            continue
        # checkbox saves True, not a number
        if isinstance(raw_quantity, bool):
            if raw_quantity:
                picked[clean_name] = 1
            continue
        try:
            quantity = int(raw_quantity)
        except (TypeError, ValueError):
            continue
        if quantity > 0:
            picked[clean_name] = quantity
    return picked


# shelf name and the description from data.py
def shelfWriteup(section):
    detail = SHELF_DETAILS.get(section, SHELF_DETAILS.get("misc", ""))
    if isinstance(detail, (list, tuple)):
        text = " ".join(str(part).strip() for part in detail if str(part).strip())
    else:
        text = str(detail).strip()
    label = SHELF_LABELS.get(section, section.replace("_", " ").title())
    return label, text


# numbers only the shelves that have food, top of the fridge down
# sorts the saved list first, then skips empty sections so the numbers dont jump
def numberedShelves(food_items):
    picked = keepRealFoods(food_items)
    sorted_bins = sort_food(picked)
    shelves = []
    number = 1

    for section in SHELF_ORDER:
        foods = sorted_bins.get(section) or []
        if not foods:
            continue
        label, detail = shelfWriteup(section)
        food_line = ", ".join(foods)
        shelves.append({
            "number": number,
            "section": section,
            "label": label,
            "foods": food_line,
            "detail": detail,
        })
        number += 1
    return shelves


# how tall the notes get at this font size, used to shrink the text if needed
def citationHeight(shelves, font_size, width):
    body_size = max(font_size - 1, 6)
    line_gap = body_size + 2
    height = font_size + 8
    if not shelves:
        return height + 40

    for shelf in shelves:
        height += font_size + 4
        food_lines = wrapText(shelf["foods"], "hebo", body_size, width)
        detail_lines = wrapText(shelf["detail"], "helv", body_size, width)
        height += (len(food_lines) + len(detail_lines)) * line_gap
        height += 7
    return height


# draws the numbered shelf notes down the right side and stops at the bottom margin
def drawCitations(page, shelves, font_size, x, y, width, bottom):
    body_size = max(font_size - 1, 6)
    line_gap = body_size + 2
    page.insert_text(
        (x, y),
        "Your fridge",
        fontsize=font_size + 2,
        fontname="hebo",
        color=key_purple,
    )
    y += font_size + 8

    if not shelves:
        for line in wrapText(
            "No food added yet. This is the fridge you picked in the app.",
            "helv",
            body_size,
            width,
        ):
            page.insert_text((x, y), line, fontsize=body_size, fontname="helv", color=ink)
            y += line_gap
        return

    for shelf in shelves:
        if y > bottom:
            break
        page.insert_text(
            (x, y),
            f"{shelf['number']}. {shelf['label']}",
            fontsize=font_size,
            fontname="hebo",
            color=key_purple,
        )
        y += font_size + 3
        for line in wrapText(shelf["foods"], "hebo", body_size, width):
            page.insert_text((x, y), line, fontsize=body_size, fontname="hebo", color=ink)
            y += line_gap
        for line in wrapText(shelf["detail"], "helv", body_size, width):
            if y > bottom:
                break
            page.insert_text((x, y), line, fontsize=body_size, fontname="helv", color=ink)
            y += line_gap
        y += 6


# jpeg bytes for pymupdf, since it doesnt take the pillow image directly
def imageBytes(fridge_image):
    if fridge_image is None:
        return None
    rgb = fridge_image.convert("RGB")
    buffer = io.BytesIO()
    rgb.save(buffer, format="JPEG", quality=85)
    return buffer.getvalue()


# fridge over the pantry, notes on the right
# both photos split the left column and the writeups use whatever width is left
# the font steps down if the notes would run off the bottom of the page
def buildFridgePdf(fridge_image, pantry_image, shelves):
    if shelves is None:
        shelves = []

    doc = pymupdf.open()
    try:
        page = doc.new_page(width=letter_width, height=letter_height)
        margin = 16
        gap = 8
        notes_top = 36
        notes_bottom = letter_height - margin

        photos = []
        if fridge_image is not None:
            photos.append(fridge_image)
        if pantry_image is not None:
            photos.append(pantry_image)

        column_height = letter_height - margin * 2
        if len(photos) > 1:
            photo_height = (column_height - gap) / 2
        else:
            photo_height = column_height

        # missing photo shouldnt crash the page, notes can still go on the right
        sized_photo = fridge_image if fridge_image is not None else pantry_image
        if sized_photo is not None and sized_photo.height:
            photo_width = photo_height * (sized_photo.width / sized_photo.height)
        else:
            photo_width = 280

        notes_x = margin + photo_width + 12
        notes_width = letter_width - notes_x - margin

        y = margin
        for image in photos:
            photo = imageBytes(image)
            if not photo:
                continue
            height = photo_width * (image.height / image.width)
            page.insert_image(
                pymupdf.Rect(margin, y, margin + photo_width, y + height),
                stream=photo,
                keep_proportion=True,
            )
            y += height + gap

        room = notes_bottom - notes_top
        font_size = 11
        while font_size > 6.5 and citationHeight(shelves, font_size, notes_width) > room:
            font_size -= 0.5

        drawCitations(page, shelves, font_size, notes_x, notes_top, notes_width, notes_bottom)
        return doc.tobytes()
    finally:
        doc.close()


# sorting key on its own page
# missing file or an empty pdf returns nothing and the button shows a warning
def buildSortingKeyPdf():
    if not sorting_key_path.is_file():
        return None

    source = pymupdf.open(sorting_key_path)
    if source.page_count < 1:
        source.close()
        return None

    doc = pymupdf.open()
    try:
        page = doc.new_page(width=letter_width, height=letter_height)
        page.show_pdf_page(page.rect, source, 0, keep_proportion=True)
        return doc.tobytes()
    finally:
        doc.close()
        source.close()
