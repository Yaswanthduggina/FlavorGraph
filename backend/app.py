 
from flask import Flask, request, jsonify
from flask_cors import CORS
from database import get_all_recipes, get_ingredients_for_recipe
from algorithms import find_best_recipe_weighted, find_missing_ingredients_weighted

app = Flask(__name__)
CORS(app)

@app.route('/api/search-recipes', methods=['POST'])
def search_recipes():
    user_ingredients = request.json.get('ingredients', {})
    
    # Check if a dictionary of ingredients was sent
    if not isinstance(user_ingredients, dict):
        return jsonify({"error": "Invalid ingredients format. Expected a dictionary."}), 400

    all_recipes = get_all_recipes()
    
    if not all_recipes:
        return jsonify({"error": "No recipes found in the database."}), 500
        
    best_recipe = find_best_recipe_weighted(user_ingredients, all_recipes)

    if not best_recipe:
        return jsonify({"error": "No matching recipe found."}), 404
        
    missing_ingredients = find_missing_ingredients_weighted(user_ingredients, best_recipe)
    recipe_details = get_ingredients_for_recipe(best_recipe['id'])

    response = {
        "recipe_name": best_recipe['name'],
        "image_url": best_recipe['image_url'],
        "ingredients": recipe_details,
        "missing_ingredients": missing_ingredients
    }
    
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)