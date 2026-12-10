# A7 — Hero Builder Part 3

## What it does
This builds on the Hero Builder by making it crash-proof and adding tests. The program runs a battle where your hero fights rounds and deals random damage, then prints a full battle report with stats. If you type letters instead of a number for the level, it catches the error with try/except and asks again instead of crashing. If the save file is missing or corrupted, it handles that with try/except/else/finally and just loads a guest hero. If you fought zero rounds, it returns 0 for average damage instead of dividing by zero. There are also four assert-based tests that run automatically before the game starts.

I found a real bug while writing the tests — `test_average_negative_total()` kept passing even though I hadn't written the assert check yet. Turns out the `assert False` I had inside the try block was getting caught by my own except handler, so the test never actually failed. I fixed it by using a boolean flag instead.

## How to run it
Make sure you have Python 3 installed, then open a terminal in this folder and run:
```
python hero_builder_part3.py
```
The tests run first. If they all pass, the game starts.

## Screenshot
![hero builder pt3 running](screenshot.png)

## Discussion prompt
**When should code raise an exception, and when should it use an assertion?**

Exceptions handle expected runtime problems caused by outside factors—like a user typing letters instead of a number or a missing save file—so the program can recover gracefully instead of crashing. Assertions catch internal logic bugs that should never happen if the code is written properly, such as my `assert bonus >= 0` check verifying my own math. In a real-world banking or checkout app, exceptions handle bad user form inputs or dropped network connections, while assertions verify during testing that internal account balances or discounts never turn negative.

## Note on AI use
I used Claude for hints while debugging and to help write this README. The actual Python code is my own work from class.
