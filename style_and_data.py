import streamlit as st


#######Style
def styles():
    st.markdown(
        """
        <style>
        .stApp {
            background-color: #510C76;
            color: white;
        }

        div.stButton > button {
            background-color: black;
            color: white;
            border: 2px solid white;
            border-radius: 10px;
        }

        div.stButton > button:hover {
            background-color: #333333;
            color: white;
            border-color: white;
        }

        div[data-testid="stWidgetLabel"],
        div[data-testid="stWidgetLabel"] p,
        div[data-testid="stNumberInput"] label,
        div[data-testid="stNumberInput"] label p {
            color: white !important;
        }

        div[data-testid="stExpander"] summary,
        div[data-testid="stExpander"] summary p {
            color: white !important;
        }

        .stMarkdown p {
            color: white;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


##################################



#food catalog
food_sections = {
    "Produce": ["Apple", "Banana", "Carrot", "Lettuce", "Spinach", "Grapes"],
    "Dairy": ["Milk", "Cheese", "Yogurt"],
    "Meat": ["Chicken", "Beef", "Pork", "Fish", "Turkey"],
    "Grains": ["Rice", "Beans"],
    "Condiments": ["Ketchup", "Mustard", "Sauce"],
    "Frozen": ["Pizza", "Ice Cream"],
    "Ready-to-eat": ["Leftovers", "Salad"],
    "Bread": ["Bread", "Bagels"],
    "Drinks": ["Orange-juice", "Lemonade"],
}




# Image dictionary to keep all the different food options
food_images = {
    "Milk": "images/Milk.png",
    "Apple": "images/Apple.png",
    "Banana": "images/Banana.png",
    "Carrot": "images/Carrot.png",
    "Lettuce": "images/Lettuce.png",
    "Spinach": "images/Spinach.png",
    "Grapes": "images/Grapes.png",
    "Cheese": "images/Cheese.png",
    "Yogurt": "images/Yogurt.png",
    "Chicken": "images/Chicken.png",
    "Beef": "images/Beef.png",
    "Pork": "images/Bacon.png",
    "Fish": "images/Fish.png",
    "Turkey": "images/Turkey.png",
    "Rice": "images/Rice.png",
    "Beans": "images/Beans.png",
    "Ketchup": "images/Ketchup.png",
    "Mustard": "images/Mustard.png",
    "Pizza": "images/Pizza.png",
    "Ice Cream": "images/Ice_Cream.png",
    "Leftovers": "images/Leftovers.png",
    "Salad": "images/Salad.png",
    "Bread": "images/Bread.png",
    "Bagels": "images/Bagels.png",
    "Orange-juice": "images/Orange-juice.png",
    "Lemonade": "images/Lemonde.png",
}



#Fridge image dictionary
fridge_images = {
    "Mini Fridge": "Base_Fridge_Image.jpg",
    "Mini Fridge with Freezer": "Base_Fridge_Freezer.jpg",
    "Standard Fridge": "Fridge_Freezer.jpg",
}
