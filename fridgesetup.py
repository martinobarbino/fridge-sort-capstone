import streamlit as st
from pathlib import Path
from PIL import Image
from style_and_data import fridge_images


#finds the fridge image path based on the selected fridge type
def get_selected_fridge_image_path():
    fridge_type = st.session_state.get("fridge_type", "Mini Fridge")
    image_folder = Path(__file__).parent / "images"
    return image_folder / fridge_images[fridge_type]


#saves the selected fridge setting
def save_fridge_setting():
    st.session_state.fridge_settings["fridge_type"] = st.session_state.fridge_type


#shows fridge image based on the selected fridge type
def show_fridge(fridge_image=None):

    if "fridge_settings" not in st.session_state:
        st.session_state.fridge_settings = {
            "fridge_type": "Mini Fridge",
        }

    if "fridge_type" not in st.session_state:
        st.session_state.fridge_type = st.session_state.fridge_settings.get(
            "fridge_type", "Mini Fridge"
        )

    fridge_type = st.selectbox(
        "Choose your fridge",
        list(fridge_images),
        key="fridge_type",
        on_change=save_fridge_setting,
    )
    st.subheader(fridge_type)

    selected_image = get_selected_fridge_image_path()
    if fridge_image is not None:
        st.image(fridge_image, caption=fridge_type, width=500)
    else:
        if not selected_image.is_file():
            st.warning(
                f"Add `images/{selected_image.name}` to show this fridge. "
                "The current fridge image is shown temporarily."
            )
            selected_image = Path(__file__).parent / "images" / "Fridge_Freezer.jpg"

        image = Image.open(selected_image).convert("RGBA").resize((600, 800))
        st.image(image, caption=fridge_type, width=500)


# Shows pantry image with sorted food next to the fridge
def show_pantry(pantry_image=None):

    st.subheader("Your Pantry")

    image_folder = Path(__file__).parent / "images"
    selected_image = image_folder / "Pantry.png"

    if pantry_image is not None:
        st.image(
            pantry_image,
            caption="Pantry",
            width=500
        )

    else:
        if not selected_image.is_file():
            st.warning(
                "Add images/Pantry.png to display the pantry."
            )
            return

        image = Image.open(selected_image).convert("RGBA")
        image = image.resize((600, 800))

        st.image(
            image,
            caption="Pantry",
            width=500
        )
