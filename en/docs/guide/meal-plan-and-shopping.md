# Meal planning and shopping

Not installed yet? See the [installation guide](installation.md).

## Meal plan

The `meal-plan` assistant plans your dinners for a week. You get a table from Monday to Sunday with the dish, cooking time and a short note. No dish appears twice, and leftovers are used the next day where it makes sense.

The first time, it asks a few short questions once: number of people, diet, allergies, cooking time and budget. Each question comes with a suggested default. If that works for you, just write "sounds good".

### What you can write

- "Make me a meal plan for this week."
- "What should I cook this week? There are four of us and we're vegetarian."
- "Please change Wednesday, I won't have time to cook."

### Where the plan is saved

- **With Google Drive:** if Google Drive is connected in Claude, the assistant creates a document "Everyday Assistant – Meal Plan" and keeps it up to date. Before it overwrites anything, it shows you the change and asks.
- **Without Google Drive:** you get the plan as a file to download (or as text to copy). The assistant doesn't save anything then. Upload the file next time and it picks up where you left off, preferences included.

At the end, the assistant asks whether it should turn the plan into a shopping list.

## Shopping list

The `shopping-list` assistant turns your meal plan into a shopping list. Quantities are scaled to your household, identical ingredients are added up, and the list is sorted by store aisle (produce, dairy and so on). It asks once what you already have at home and takes that off. If that's too much, write "just do it" and you get the full list to tick off yourself.

It never orders anything. If you need the list in a grocery app, you get it as plain text to copy and place the order yourself.

### What you can write

- "Yes, turn it into a shopping list."
- "What do I need to buy? I'm making pasta three nights."
- "Make one shopping list for this week and next week. I still have pasta and rice."

### Where the list is saved

- **With Google Drive:** the assistant creates a document "Everyday Assistant – Shopping List". Before it overwrites anything, it shows you the change and asks.
- **Without Google Drive:** you get the list as a file `shopping-list.md` to download (or as text to copy). The assistant doesn't save anything then.
