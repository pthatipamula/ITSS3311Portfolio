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

Exceptions are for things that you expect could go wrong during normal use — a user types "abc" instead of a number, a file doesn't exist, a network request fails. You catch those with try/except so the program handles them instead of crashing. Assertions are different — they check for bugs in your own code, stuff that should literally never happen if your logic is correct. In my program I used `assert bonus >= 0` because if the bonus is negative, that's a mistake in my code, not something the user did. The key difference is that you can turn assertions off in production for speed, but exceptions always run because bad user input can happen anytime.

## Note on AI use
I used Claude for hints while debugging and to help write this README. The actual Python code is my own work from class.
