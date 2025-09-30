-- Drop tables if they exist to allow for a clean setup

DROP TABLE IF EXISTS recipe_ingredients;

DROP TABLE IF EXISTS recipes;

DROP TABLE IF EXISTS ingredients;



-- Create the recipes table

CREATE TABLE recipes (
 id SERIAL PRIMARY KEY,

 name VARCHAR(255) NOT NULL,

 image_url VARCHAR(255)

);



-- Create the ingredients table

CREATE TABLE ingredients (
 id SERIAL PRIMARY KEY,
 name VARCHAR(255) NOT NULL

);



-- Create the linking table for recipes and ingredients (the weighted graph)

CREATE TABLE recipe_ingredients (

 recipe_id INTEGER REFERENCES recipes(id),
 ingredient_id INTEGER REFERENCES ingredients(id),
 step_number INTEGER NOT NULL,
 quantity VARCHAR(50) NOT NULL,
 PRIMARY KEY (recipe_id, ingredient_id)

);



-- Insert only the Spicy Chicken Curry recipe

INSERT INTO recipes (name, image_url) VALUES

('Spicy Chicken Curry', 'images/spicy_chicken_curry.jpg');



-- Insert a comprehensive list of ingredients

INSERT INTO ingredients (name) VALUES

('Oil'), ('Onion'), ('Cumin seeds'), ('Ginger-garlic paste'), ('Turmeric powder'),

('Red chili powder'), ('Coriander powder'), ('Chicken'), ('Salt'), ('Water'),

('Garam masala'), ('Cilantro'), ('Tomatoes');



-- Link ingredients to Spicy Chicken Curry with quantities

INSERT INTO recipe_ingredients (recipe_id, ingredient_id, step_number, quantity) VALUES

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Oil'), 1, '2 tbsp'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Cumin seeds'), 2, '1 tsp'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Onion'), 3, '1 large, chopped'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Ginger-garlic paste'), 4, '1 tbsp'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Tomatoes'), 5, '2 medium, pureed'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Turmeric powder'), 6, '1/2 tsp'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Red chili powder'), 7, '1 tsp'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Coriander powder'), 8, '2 tsp'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Chicken'), 9, '500g, boneless'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Salt'), 10, 'as per taste'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Water'), 11, '1 cup'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Garam masala'), 12, '1/2 tsp'),

((SELECT id FROM recipes WHERE name = 'Spicy Chicken Curry'), (SELECT id FROM ingredients WHERE name = 'Cilantro'), 13, 'for garnish'); 