## fridge-sort-capstone
Team: Sean Marlow, Joshua Choi, Martin Miller
Univeristy: Unviersity of St. Thomas

# Project overview
We at Fridge Freinds are developing a system in python for students or anyone who own a fridge to gain the knowledge of fridge orginization. Having user imput create the costume image for food storage for that specific user.

# Features
- Interactive UI created using the Streamlit package for slecting food items.
- Food orginization inspired by the key brought from Carly Setter and the department of Sustainability.
- The fridge is set up into the section of top shelf, middle shelf, bottom shelf, drawers, doors, and freezer. 
- After sorting, click a food image below the layout to see why the app placed it there.
- For food that does not specificly get added into the fridge we have created the "pantry" option
- Image mutations are created using the package called Pillow with in python. 

# Technologies 
- Python: Apllication and sorting logic
- Streamlit: Interactive web development tool
- Pillow(PIL): Image customization tool
- HTML/CSS: UI for sythin within Streamlit
- Git/GitHub: Verson control

## Getting Started

# Prerequisites
Install Python 3.9 and Git

# Installation
1. clone the repository 
2. Open the terminal
3. Run this code
python -m pip install -r requirements.txt
4. then run this to start the application
python -m streamlit run fridgeapp.py

This will open a local host and will open the application on your brower.

# How it Works
1. Choose food items from the lists of food in the drop down menus.
2. Select the fridge you have to sort your specific food.
3. Preview your food before custome sorting.
4. Click the sort button to vizualize the food with in the specified fridge.
5. Click a food image below the layout to see its placement explanation.
6. If you want to choose new food or a different kind of fridge, click the clear items button.

# Project Structure
fridge-sort-capstone/
├── app.py             # Main Streamlit interface
├── sorting_method.py   # Food classification and sorting logic
├── data.py        # Data where present
├── style.py        # Styling of UI or the main page of the Application
├── setup.py        # Typing of fridge layout
├── food_pdf.py         # PDF downloadable option   
├── images/                  # Fridge, pantry, and food image assets
├── requirements.txt         # Python dependencies, where present
└── README.md                # Project documentation

# Development and Collaboration
All team members having been utilizing branch and version control to develop the main application within the main branch. One main concept before merging anything to main clarify that the application runs and the sorting logic, images, and interface remain working before final commit.


