"""Entry writer for the Indonesian recipe bounty.
A recipe, written exactly as given — no edits to the wording."""
import os

ENTRY = """Nasi Goreng

Serves 2. Use 300g cold day-old rice — fresh rice turns to mush.

Heat 2 tbsp oil in a wok over high heat. Fry 2 eggs sunny-side up, set aside. Fry 3 sliced shallots, 3 garlic cloves and 1 red chilli until fragrant, about 1 minute.

Add 200g chicken or prawns, cook until done. Stir in the rice, 2 tbsp kecap manis, 1 tbsp soy sauce and 1 tsp shrimp paste. Toss 3 minutes until the grains are smoky and coated.

Serve with the fried egg on top, cucumber, tomato, a spoon of sambal and a squeeze of lime. Krupuk on the side if you have it."""

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()
