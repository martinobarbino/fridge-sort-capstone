import streamlit as st


def save_fridge_setting(setting):
    st.session_state.fridge_settings[setting] = st.session_state[setting]


def show_fridge():
    st.markdown("<h2 style='text-align: center; color: white;'>Your Fridge</h2>", unsafe_allow_html=True)

    if "fridge_settings" not in st.session_state:
        st.session_state.fridge_settings = {
            "fridge_size": "Mini",
            "shelf_count": 0,
            "drawer_count": 0,
            "door_shelf_count": 0,
            "has_freezer": False,
        }

    for setting, value in st.session_state.fridge_settings.items():
        if setting not in st.session_state:
            st.session_state[setting] = value

    fridge_size = st.selectbox(
        "Choose your fridge size",
        ["Mini", "Standard", "Large"],
        key="fridge_size",
        on_change=save_fridge_setting,
        args=("fridge_size",),
    )
    st.subheader(f"{fridge_size} Fridge")

    left_column, right_column = st.columns(2)

    with left_column:
        with st.container(border=True):
            st.markdown("### Shelves")
            label_column, quantity_column = st.columns([2, 1])
            label_column.write("Number of shelves")
            shelf_count = quantity_column.number_input(
                "Shelves quantity",
                min_value=0,
                step=1,
                key="shelf_count",
                label_visibility="collapsed",
                on_change=save_fridge_setting,
                args=("shelf_count",),
            )

        with st.container(border=True):
            st.markdown("### Drawers")
            label_column, quantity_column = st.columns([2, 1])
            label_column.write("Number of drawers")
            drawer_count = quantity_column.number_input(
                "Drawers quantity",
                min_value=0,
                step=1,
                key="drawer_count",
                label_visibility="collapsed",
                on_change=save_fridge_setting,
                args=("drawer_count",),
            )

    with right_column:
        with st.container(border=True):
            st.markdown("### Door Shelves")
            label_column, quantity_column = st.columns([2, 1])
            label_column.write("Number of door shelves")
            door_shelf_count = quantity_column.number_input(
                "Door shelves quantity",
                min_value=0,
                step=1,
                key="door_shelf_count",
                label_visibility="collapsed",
                on_change=save_fridge_setting,
                args=("door_shelf_count",),
            )

        with st.container(border=True):
            st.markdown("### Freezer")
            has_freezer = st.checkbox(
                "Enable freezer",
                key="has_freezer",
                on_change=save_fridge_setting,
                args=("has_freezer",),
            )

    if st.button("Preview Fridge"):
        st.subheader("Fridge Preview")
        st.write(f"**Size:** {fridge_size}")
        st.write(f"**Shelves:** {shelf_count}")
        st.write(f"**Drawers:** {drawer_count}")
        st.write(f"**Door shelves:** {door_shelf_count}")
        st.write(f"**Freezer:** {'Yes' if has_freezer else 'No'}")
