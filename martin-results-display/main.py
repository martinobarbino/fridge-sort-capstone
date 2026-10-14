import streamlit as st

Shelf_Names = {
    "top_shelf": "Top shelf",
    "middle_shelf": "Middle shelf",
    "bottom_shelf": "Bottom shelf",
    "drawer": "Drawer",
    "freezer": "Freezer",
    "door": "Door",
    "outside": "Outside the fridge",
    "misc": "Other",
}

Recommendations = {
    "top_shelf": "Ready-to-eat food goes up top so you see it first.",
    "middle_shelf": "Keep dairy on the middle shelf.",
    "bottom_shelf": "Raw meat stays on the bottom so it can't drip on other food.",
    "drawer": "Put produce in the drawer.",
    "freezer": "Frozen food goes in the freezer.",
    "door": "Condiments and drinks can go on the door.",
    "outside": "Bread doesn't need to be in the fridge.",
    "misc": "These didn't match a bin. Put them wherever there's room.",
}

def receive_results(sorted_bins):
    for bin_name, bin_contents in sorted_bins.items():
        # skip empty shelves so we don't print []
        if len(bin_contents) == 0:
            continue

        foods = ", ".join(bin_contents)
        label = Shelf_Names.get(bin_name, bin_name)
        st.write(f"**{label}:** {foods}")
        st.write(Recommendations.get(bin_name, "No recommendation for this one."))
    st.divider()