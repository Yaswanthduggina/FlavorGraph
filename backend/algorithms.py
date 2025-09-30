def calculate_match_score(user_ingredients, recipe):
    """
    Calculates a match score for a recipe based on user's available ingredients.
    A simple greedy approach: count how many ingredients match.
    """
    user_ingredient_names = {ing.lower() for ing in user_ingredients.keys()}
    recipe_ingredient_names = {ing['name'].lower() for ing in recipe['ingredients']}
    
    match_count = len(user_ingredient_names.intersection(recipe_ingredient_names))
    return match_count

def find_best_recipe_weighted(user_ingredients, all_recipes):
    """
    Finds the best recipe using a greedy algorithm.
    It returns the recipe with the highest number of matching ingredients.
    """
    best_score = -1
    best_recipe = None
    
    for recipe in all_recipes:
        score = calculate_match_score(user_ingredients, recipe)
        if score > best_score:
            best_score = score
            best_recipe = recipe
            
    return best_recipe

def find_missing_ingredients_weighted(user_ingredients, recipe):
    """
    Identifies ingredients in the recipe that the user is missing.
    """
    user_ingredient_names = {ing.lower() for ing in user_ingredients.keys()}
    missing = []
    
    for ingredient in recipe['ingredients']:
        if ingredient['name'].lower() not in user_ingredient_names:
            missing.append({
                "name": ingredient['name'],
                "quantity": ingredient['quantity']
            })
            
    return missing 
