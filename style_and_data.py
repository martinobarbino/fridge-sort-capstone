import streamlit as st

icon = "images/logo.jpeg"

#######Style
def styles():
    st.markdown(
    """
    <style>
    .stApp {
        background-color: #fdfdfd;
        color: #510C76;
    }

    .block-container {
        padding-top: 0rem;
        max-width: 100%;
    }

    .top-navbar {
        background: linear-gradient(90deg, #510C76 0%, #6a1a8c 100%);
        color: white;
        padding: 18px 35px;
        display: flex;
    }

    .main-navbar {
        background-color: white;
        padding: 25px 35px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid #e9e2ef;
    }

    .logo-text {
        color: #510C76;
        font-size: 24px;
        font-weight: 800;
    }

    .nav-links {
        display: flex;
        gap: 35px;
        color: #510C76;
        font-size: 17px;
        font-weight: 600;
    }

    .nav-links a {
        color: #510C76;
        text-decoration: none;
    }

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
        min-height: 360px;
        display: flex;
        align-items: center;
        padding: 50px;
        overflow: hidden;
        border-radius: 0 0 16px 16px;
        box-shadow: 0 6px 18px rgba(81,12,118,0.12);
    }

    .hero-content h1 {
        color: white;
        font-size: clamp(2.3rem, 4vw, 4rem);
        font-weight: 700;
        margin: 0;
        line-height: 1.1;
    }

    .hero-content p {
        color: white;
        font-size: clamp(1rem, 1.6vw, 1.5rem);
        margin-top: 10px;
        font-weight: 500;
    }

    div.stButton > button {
        background-color: #111111;
        color: white;
        border: 1px solid #111111;
        border-radius: 10px;
        font-weight: 600;
        padding: 0.55rem 1rem;
        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        background-color: #2a2a2a;
        border-color: #2a2a2a;
        color: white;
    }

    div[data-testid="stWidgetLabel"],
    div[data-testid="stWidgetLabel"] p,
    div[data-testid="stNumberInput"] label,
    div[data-testid="stNumberInput"] label p {
        color: #510C76 !important;
        font-weight: 600;
    }

    div[data-testid="stExpander"] summary,
    div[data-testid="stExpander"] summary p {
        color: #510C76 !important;
        font-weight: 600;
    }

    .stMarkdown p {
        color: #510C76;
    }
    </style>
    """,
    unsafe_allow_html=True
    )
    st.set_page_config(page_title="Fridge Sorter", page_icon = icon)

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
                <img src = "https://th.bing.com/th/id/ODF.S7NFhRJUuuRBRcXcqGTn5A?w=32&h=32&qlt=90&pcl=fffffa&o=6&pid=1.2">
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

    st.markdown(
        """
        <div class="hero-banner">
            <div class="hero-content">
                <h1 style="color: white; text-shadow: 0 2px 10px rgba(0,0,0,0.25);">Fridge Friends, Sorting</h1>
                <p style="color: white; text-shadow: 0 2px 10px rgba(0,0,0,0.25);">Organize your fridge. Try and reduce food waste.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    

##################################


##################################



#food catalog
food_sections = {
    "Produce": ["Apple", "Carrot", "Lettuce", "Spinach", "Grapes", 
                "Watermelon", "Orange", "Lemon"],
    "Dairy": ["Milk", "Cheese", "Yogurt", "Butter"],
    "Protein": ["Chicken", "Burger", "Pork", "Fish", "Turkey", "Eggs", 
                "Raw Fish", "Raw Turkey", "Ground Beef", "Hotdog"],
    "Grains": ["Rice", "Beans"],
    "Condiments": ["Ketchup", "Mustard"],
    "Frozen": ["Pizza", "Ice Cream"],
    "Ready-to-eat": ["Leftovers", "Salad"],
    "Drinks": ["Orange-juice", "Lemonade"],
    "Pantry": ["Banana", "Tomato", "Garlic", "Bread", "Bagels"]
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
    "Ice Cream": "images/Ice Cream.png",
    "Leftovers": "images/Leftovers.png",
    "Salad": "images/Salad.png",
    "Bread": "images/Bread.png",
    "Bagels": "images/Bagels.png",
    "Orange-juice": "images/Orange-juice.png",
    "Lemonade": "images/Lemonade.png",
    "Hotdog": "images/Hotdog.png",
    "Butter": "images/Butter.png",
    "Watermelon": "images/Watermelon.png",
    "Burger": "images/Burger.png",
    "Bacon": "images/Bacon.png",
    "Eggs": "images/Eggs.png",
    "Raw Chicken": "images/Raw Chicken.png",
    "Raw Fish": "images/Raw Fish.png",
    "Raw Turkey": "images/Raw Turkey.png",
    "Ground Beef": "images/Ground Beef.png",
    "Orange": "images/Orange.png",
    "Lemon": "images/Lemon.png",
    "Tomato": "images/Tomato.png",
    "Garlic": "images/Garlic.png",

}



#Fridge image dictionary
fridge_images = {
    "Mini Fridge": "Mini_Fridge.jpeg",
    "Mini Fridge with Freezer": "Mini_Fridge_Freezer.jpeg",
    "Standard Fridge": "Fridge_Freezer.jpg",
}