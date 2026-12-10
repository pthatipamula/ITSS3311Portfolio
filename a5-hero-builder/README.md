# A5 — Hero Builder Toolkit

## What it does
This is a menu-driven RPG toolkit. You pick from a menu to create a hero, roll for damage, or try to level up. Each one is its own function, `create_hero()` defaults to a Warrior role unless you pick something else, `roll_damage()` rolls random damage between 1 and 10 plus an optional bonus, and `level_up()` checks if your XP is enough based on your current level. The menu keeps looping until you press Q. All three functions return their results instead of just printing, so the main loop decides what to show.

## How to run it
Make sure you have Python 3 installed, then open a terminal in this folder and run:
```
python hero_builder.py
```

## Screenshot
![hero builder running](screenshot.png)

## Discussion prompt
**Why do well-designed functions return values instead of printing them?**

When a function simply outputs an answer, it is possible to only ever show that answer on screen. But if a function returns a value, then anything that called it can do anything with it as it prints the value, store it, pass it to another function, or use it in a calculation. In my program `roll_damage()` returns the damage value and a message. Presently, the menu just prints out the message. However, if I wanted to build a battle system, I could use that damage value, and subtract it from an enemy's health without modifying the function at all. APIs function like this. Stripe doesn't print your payment details to a browser, instead, Stripe returns your payment details so that your application knows what to do with it.

## Note on AI use
The entire code was written by me and there was no AI use in my code. The AI use was mainly in the debugging process of writing the code.

