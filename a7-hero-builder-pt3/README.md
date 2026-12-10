# A7 — Hero Builder Part 3

## What it does

This builds upon the Hero Builder to make it robust and error-proof. The program runs the Battle simulation where your character fights for rounds, dealing random damage, and prints the complete report. If the user types letters instead of a number for level then the exception is caught using the try/except block, and the user is asked again to enter proper input instead of crashing the application. If the save file is missing or corrupted then exception is caught using the try/except/else/finally clause. If the user did zero rounds then it returns the value zero for average damage instead of dividing by zero. The program comes with four assert-based unit tests that run automatically each time the program starts.

During the development process of unit tests, I uncovered a bug in my code the test_average_negative_total() kept passing until I had not written the assert statement. The test did not fail due to the fact that the assert False which had been implemented inside the try block was caught by my own except block. To eliminate this issue, I used the boolean variable as a substitute for the assert False statement.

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

Exceptions are for things that you expect could go wrong during normal use a user types "abc" instead of a number, a file doesn't exist, a network request fails. You catch those with try/except so the program handles them instead of crashing. Assertions are different they check for bugs in your own code, stuff that should literally never happen if your logic is correct. In my program I used `assert bonus >= 0` because if the bonus is negative, that's a mistake in my code, not something the user did. The key difference is that you can turn assertions off in production for speed, but exceptions always run because bad user input can happen anytime.

## Note on AI use
The entire code was written by me and there was no AI use in my code. The AI use was mainly in the debugging process of writing the code.
