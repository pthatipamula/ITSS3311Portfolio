# A5 — Hero Builder Toolkit

## What it does
This is a menu-driven RPG toolkit. You pick from a menu to create a hero, roll for damage, or try to level up. Each one is its own function — `create_hero()` defaults to a Warrior role unless you pick something else, `roll_damage()` rolls random damage between 1 and 10 plus an optional bonus, and `level_up()` checks if your XP is enough based on your current level. The menu keeps looping until you press Q. All three functions return their results instead of just printing, so the main loop decides what to show.

## How to run it
Make sure you have Python 3 installed, then open a terminal in this folder and run:
```
python hero_builder.py
```

## Screenshot
![hero builder running](screenshot.png)

## Discussion prompt
**Why do well-designed functions return values instead of printing them?**

If a function just prints its answer, you can only ever send that answer to the screen. But if it returns the value, the code that called it can do whatever it wants with it — print it, save it, pass it to another function, or use it in a calculation. In my program `roll_damage()` returns the damage number and a message. Right now the menu just prints the message, but if I wanted to build a full battle system I could take that damage number and subtract it from an enemy's health without touching the function at all. That's basically how APIs work — Stripe doesn't print your payment info to a screen, it returns the data so your app can decide what to do with it.

## Note on AI use
I used Claude for hints while debugging and to help write this README. The actual Python code is my own work from class.
