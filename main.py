import os

# Nasi Goreng: a classic Indonesian fried rice, kept short and cookable.
recipe = """Nasi Goreng (Indonesian Fried Rice)

Serves 2. Ingredients: 2 cups cold cooked rice, 2 eggs, 150g chicken, sliced, 3 shallots, 2 garlic cloves, 2 red chilies, 2 tbsp kecap manis, 1 tbsp soy sauce, 1 tsp shrimp paste, 2 tbsp oil, salt, cucumber and tomato to serve.

1. Fry the eggs and set them aside. 2. Fry the shallots, garlic, chilies and shrimp paste in oil until fragrant. 3. Add the chicken and cook it through. 4. Add the rice, kecap manis and soy sauce; stir-fry on high heat for 3 minutes. 5. Season with salt, top with the fried egg, cucumber and tomato."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(recipe)
