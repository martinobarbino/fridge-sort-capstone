import streamlit as st
from pathlib import Path


image_folder = Path(__file__).parent / "images"
image_path = image_folder / "banner.jpg"

#######Style
def styles():

    st.markdown(
    """
    <style>
    /* White Background */
    .stApp {
        background-color: white;
        color: #510C76;
    }

    /* Purple Navigation Bar */
    .top-navbar {
        background-color: #510C76;
        color: white;
        padding: 18px 35px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 16px;
        font-weight: 500;
    }

    /* Reduce Streamlit default spacing */
    .block-container {
        padding-top: 0rem;
        max-width: 100%;
    }

    /* Black Buttons */
    div.stButton > button {
        background-color: black;
        color: white;
        border: 2px solid white;
        border-radius: 10px;
    }

    /* Button Hover */
    div.stButton > button:hover {
        background-color: #333333;
        color: white;
        border-color: white;
    }

    /* Make Food Labels Dark */
    div[data-testid="stWidgetLabel"],
    div[data-testid="stWidgetLabel"] p,
    div[data-testid="stNumberInput"] label,
    div[data-testid="stNumberInput"] label p {
        color: #510C76 !important;
    }

    /* Make Expander Headings Purple */
    div[data-testid="stExpander"] summary,
    div[data-testid="stExpander"] summary p {
        color: #510C76 !important;
    }

    /* General Text */
    .stMarkdown p {
        color: #510C76;
    }

    /* White Navigation Bar */
    .main-navbar {
        background-color: white;
        padding: 25px 35px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid #ddd;
    }

    .logo-text {
        color: #510C76;
        font-size: 24px;
        font-weight: bold;
    }

    .nav-links {
        display: flex;
        gap: 35px;
        color: #510C76;
        font-size: 17px;
        font-weight: 600;
    }

    /* Large Banner */
    .hero-banner {
        position: relative;
        background-image:
            linear-gradient(
                90deg,
                rgba(81, 12, 118, 0.82) 0%,
                rgba(81, 12, 118, 0.68) 45%,
                rgba(81, 12, 118, 0.25) 100%
            ),
            url("https://www.stthomas.edu/_media-library/_images/about/1920x1080/stewardship-garden-students.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        min-height: 400px;
        display: flex;
        align-items: center;
        padding: 50px;
        overflow: hidden;
    }

    .hero-content {
        position: relative;
        z-index: 1;
    }

    .hero-content h1 {
        color: white;
        font-size: 65px;
        font-weight: 400;
        margin: 0;
    }

    .hero-content p {
        color: white;
        font-size: 22px;
        margin-top: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
    )

    #CSS style
        # Purple Navigation Bar
    st.markdown(
        """
        <div class="top-navbar">
            <span>University of St. Thomas Sustainability</span>
            <span>Fridge Sort Application</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="main-navbar">
            <div class="logo-text">
                University of St. Thomas
            </div>
            <div class="nav-links">
                <a href = "https://www.stthomas.edu/about/sustainability/" target = "_blank">
                    Sustainability
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.image(image_path)

    st.markdown(
        """ 
        </style>
        <div class = "image-container">
            <div class = "overlay-text"> Organize your fridge. Try and reduce food waste
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )
    

##################################


##################################

#images for front-end
front_images = {
    "Banner": "banner.jpg"
}



#food catalog
food_sections = {
    "Produce": ["Apple", "Carrot", "Lettuce", "Spinach", "Grapes"],
    "Dairy": ["Milk", "Cheese", "Yogurt"],
    "Meat": ["Chicken", "Beef", "Pork", "Fish", "Turkey"],
    "Grains": ["Rice", "Beans"],
    "Condiments": ["Ketchup", "Mustard"],
    "Frozen": ["Pizza", "Ice Cream"],
    "Ready-to-eat": ["Leftovers", "Salad"],
    "Drinks": ["Orange-juice", "Lemonade"],
    "Pantry": ["Banana", "Tomato", "Garlic", "Bread"]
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
    "Butter": "images/Butter.png",
    ""

    ##################Ready-To-Eat###################
    "Burger": "images/Burger.png",
    



}



#Fridge image dictionary
fridge_images = {
    "Mini Fridge": "Base_Fridge_Image.jpg",
    "Mini Fridge with Freezer": "Base_Fridge_Freezer.jpg",
    "Standard Fridge": "Fridge_Freezer.jpg",
}
