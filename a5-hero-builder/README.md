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

When a function only prints output, the result is trapped on the screen and cannot be reused elsewhere in the program. Returning values instead lets the calling code store, calculate, or pass that data to other functions without rewriting the underlying logic. In my toolkit, `roll_damage()` returns the damage number so a future battle loop could subtract it directly from enemy health. Real-world payment APIs like Stripe work the same way by returning structured transaction data to your application rather than printing directly to a user's browser.

## Note on AI use
The entire code was written by me and there was no AI use in my code. The AI use was mainly in the debugging process of writing the code.
