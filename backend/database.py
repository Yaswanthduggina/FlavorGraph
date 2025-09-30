# import psycopg2
# from psycopg2.extras import DictCursor

# # Update these with your PostgreSQL details
# DB_NAME = "flavorgraph_db"
# DB_USER = "postgres"
# DB_PASS = "password" # <-- REPLACE with your password

# def get_db_connection():
#     try:
#         conn = psycopg2.connect(f"dbname={DB_NAME} user={DB_USER} password={DB_PASS}")
#         return conn
#     except psycopg2.OperationalError as e:
#         print(f"Error connecting to the database: {e}")
#         return None

# def get_all_recipes():
#     conn = get_db_connection()
#     if not conn:
#         return []
    
#     with conn.cursor(cursor_factory=DictCursor) as cur:
#         cur.execute("SELECT id, name, image_url FROM recipes;")
#         recipes = cur.fetchall()
        
#         if not recipes:
#             return []
            
#         for recipe in recipes:
#             recipe['ingredients'] = get_ingredients_for_recipe(recipe['id'])
            
#     conn.close()
#     return recipes

# def get_ingredients_for_recipe(recipe_id):
#     conn = get_db_connection()
#     if not conn:
#         return []
    
#     with conn.cursor(cursor_factory=DictCursor) as cur:
#         cur.execute("""
#             SELECT i.name, ri.step_number, ri.quantity
#             FROM recipe_ingredients ri
#             JOIN ingredients i ON ri.ingredient_id = i.id
#             WHERE ri.recipe_id = %s
#             ORDER BY ri.step_number;
#         """, (recipe_id,))
#         ingredients = cur.fetchall()
        
#     conn.close()
#     return ingredients



import psycopg2
from psycopg2.extras import DictCursor

# Update these with your PostgreSQL details
DB_NAME = "flavorgraph_db"
DB_USER = "postgres"
DB_PASS = "password"  # <-- REPLACE with your password

def get_db_connection():
    try:
        conn = psycopg2.connect(f"dbname={DB_NAME} user={DB_USER} password={DB_PASS}")
        return conn
    except psycopg2.OperationalError as e:
        print(f"Error connecting to the database: {e}")
        return None

def get_all_recipes():
    conn = get_db_connection()
    if not conn:
        return []
        
    with conn.cursor(cursor_factory=DictCursor) as cur:
        cur.execute("SELECT id, name, image_url FROM recipes;")
        recipes = cur.fetchall()
                
        if not recipes:
            conn.close()
            return []
                    
        # Convert each RealDictRow to a regular dictionary and add ingredients
        result = []
        for recipe in recipes:
            recipe_dict = dict(recipe)  # Convert RealDictRow to dict
            recipe_dict['ingredients'] = get_ingredients_for_recipe(recipe_dict['id'])
            result.append(recipe_dict)
                
    conn.close()
    return result

def get_ingredients_for_recipe(recipe_id):
    conn = get_db_connection()
    if not conn:
        return []
        
    with conn.cursor(cursor_factory=DictCursor) as cur:
        cur.execute("""
            SELECT i.name, ri.step_number, ri.quantity
            FROM recipe_ingredients ri
            JOIN ingredients i ON ri.ingredient_id = i.id
            WHERE ri.recipe_id = %s
            ORDER BY ri.step_number;
        """, (recipe_id,))
        ingredients = cur.fetchall()
        
        # Convert ingredients to regular dictionaries as well
        ingredients_list = [dict(ingredient) for ingredient in ingredients]
            
    conn.close()
    return ingredients_list