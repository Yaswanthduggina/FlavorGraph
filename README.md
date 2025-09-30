# FlavorGraph: Intelligent Recipe Navigator

This is a full-stack web application that helps users find recipes based on the ingredients they have.

## Features ✨

- **Intelligent Recipe Search:** Uses a greedy algorithm to find the best-matched recipe.
- **Ingredient Gap Analysis:** Identifies and lists missing ingredients.
- **Dynamic Graph Visualization:** Displays the cooking flow as an interactive graph.

## Technologies Used 💻

- **Backend:** Python, Flask, PostgreSQL
- **Frontend:** HTML, CSS, JavaScript, D3.js

## Setup and Installation ⚙️

1.  **Clone the repository:** `git clone [repository-url]`
2.  **Set up the backend:**
    - Navigate to the project folder and create a virtual environment: `python -m venv venv`
    - Activate the environment: `venv\Scripts\activate`
    - Install dependencies: `pip install -r requirements.txt`
3.  **Database Setup:**
    - Install PostgreSQL and create a database named `flavorgraph_db`.
    - Run the SQL script to create tables and populate data: `psql -U postgres -d flavorgraph_db -f backend/schema/data.sql`
4.  **Run the application:**
    - Start the backend server: `python -m flask run`
    - Open `frontend/index.html` in your web browser.

## Usage 🚀

1.  Enter your ingredients and quantities in the text box (e.g., `onion:1, chicken:500g, salt:1 tsp`).
2.  Click "Find Recipe" to see the results.
