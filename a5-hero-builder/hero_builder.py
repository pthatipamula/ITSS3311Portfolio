# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Puneeth Thatipamula
# Date: October 5, 2026
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================
import random

# Step 1: create_hero()
def create_hero(name, role="Warrior"):
    """Creates and returns a formatted hero description string."""
    return f"{name} the {role}"

# Step 2: roll_damage()
def roll_damage(weapon, bonus=0):
    """Rolls random base damage and returns the total and a description message."""
    # Roll a random base damage from 1 to 10
    base = random.randint(1, 10)
    total = base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message

# Step 3: level_up()
def level_up(current_level, xp_earned=50):
    """Calculates if earned XP is enough to level up based on current level * 100."""
    # Trickiest Logic: XP needed scales dynamically with the current level.
    xp_needed = current_level * 100
    
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level

# Step 4: The Menu Loop
playing = True
while playing:
    print("\n1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter hero name: ")
        default_check = input("Use default role (Warrior)? (Y/N): ").strip().upper()
        
        if default_check == "Y":
            hero_result = create_hero(name)
        else:
            role = input("Enter role: ")
            hero_result = create_hero(name, role)
            
        print(f"{hero_result} has entered the realm!")

    elif choice == "2":
        weapon = input("Enter weapon: ")
        default_check = input("Use default bonus (0)? (Y/N): ").strip().upper()
        
        if default_check == "Y":
            total, msg = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus: "))
            total, msg = roll_damage(weapon, bonus)
            
        print(msg)

    elif choice == "3":
        current_level = int(input("Enter current level: "))
        default_check = input("Use default XP gain (50)? (Y/N): ").strip().upper()
        
        if default_check == "Y":
            new_level = level_up(current_level)
        else:
            xp_earned = int(input("Enter XP earned: "))
            new_level = level_up(current_level, xp_earned)
            
        if new_level > current_level:
            print(f"Level up! You are now level {new_level}.")
        else:
            print(f"Not enough XP to level up. Still level {current_level}.")

    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False
    else:
        print("Invalid choice. Please choose 1, 2, 3, or Q.")