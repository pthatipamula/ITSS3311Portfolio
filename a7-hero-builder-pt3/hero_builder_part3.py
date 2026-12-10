# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 7: Hero Builder Part 3
# Student Name: Puneeth Thatipamula
# Date: December 9, 2026
# File: hero_builder_part3.py
#
# Description:
# Makes Hero Builder crash-proof with exceptions and
# assertions, and proves it with plain assert tests.
# Uses: try/except/else/finally, raise, assert, file I/O
# =========================================================
#
# DEBUG NOTE:
# Bug: test_average_negative_total() kept passing even before
# I added the assert inside average_damage().
# How I found it: Traced the try/except block and noticed
# assert False inside the try block was being caught by my
# own except AssertionError handler.
# How I fixed it: Removed assert False from the try block
# and checked a boolean flag (raised) after the try/except.

import random

SAVE_FILE = "hero_save.txt"


def roll_damage(weapon, bonus):
    assert bonus >= 0, "Bonus can't be negative"
    base = random.randint(1, 10)
    total = base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message


def level_up(level, xp):
    if xp >= level * 100:
        return level + 1
    return level


# Step 1: Handle Bad Input
def get_level():
    while True:
        try:
            level = int(input("Enter hero level (1-20): "))
            if level < 1 or level > 20:
                raise ValueError("Level out of range")
            return level
        except ValueError:
            print("Invalid level. Enter a whole number from 1 to 20.")


def get_rounds():
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            if rounds < 0:
                raise ValueError("Rounds cannot be negative")
            return rounds
        except ValueError:
            print("Invalid rounds. Enter a whole number, 0 or more.")


# Step 2: Damage Report
def average_damage(total, rounds):
    # Using assert here because a negative total indicates a bug in our own code,
    # whereas try/except handles invalid user input or a 0-round battle at runtime.
    assert total >= 0, "Total damage can't be negative"
    try:
        return total / rounds
    except ZeroDivisionError:
        return 0


# Step 3: Load the Hero (try / except / else / finally)
def load_hero(filename):
    hero = None
    try:
        with open(filename, "r") as f:
            line = f.read().strip()
        name, role, hero_id, email = line.split(",")
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
    except ValueError:
        print("Save file is damaged. Using a guest hero.")
    else:
        hero = {"name": name, "role": role}
    finally:
        print("Guild records check complete.")
    return hero


# Step 4: Run the Battle and Print the Report
def run_battle(weapon, bonus, rounds):
    total = 0
    for round_num in range(1, rounds + 1):
        damage, message = roll_damage(weapon, bonus)
        print(f"Round {round_num}: {message}")
        total += damage
    return total


def print_report(hero, level, rounds, total, average, new_level):
    print()
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")


# Step 5: Write Your Tests
def test_average_normal():
    assert average_damage(30, 3) == 10


def test_average_zero_rounds():
    assert average_damage(25, 0) == 0


def test_average_negative_total():
    raised = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        raised = True
    assert raised, "Negative total should have raised AssertionError"


def test_level_up():
    assert level_up(1, 100) == 2
    assert level_up(1, 50) == 1


def run_tests():
    test_average_normal()
    test_average_zero_rounds()
    test_average_negative_total()
    test_level_up()
    print("All tests passed!")


# Step 6: Put It All Together
def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero(SAVE_FILE)
    if hero is None:
        hero = {"name": "Guest", "role": "Warrior"}
    level = get_level()
    rounds = get_rounds()
    bonus = level // 5
    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total * 10)
    print_report(hero, level, rounds, total, average, new_level)


if __name__ == "__main__":
    main()