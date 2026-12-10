# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Puneeth Thatipamula
# Date: September 21, 2026
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

# Step 1: The grade book set up takes place during this step.
gradebook = {
    "Maria": [88, 92, 79],
    "Kevin": [75, 80, 85, 90],
    "Alex": [95, 91, 88]
}

# Step 2: The user is required to enter their name which is checked through the database.
name = input("Enter a student's name: ")

if name in gradebook:
    scores = gradebook[name]
    
    # Step 3: Once the student is found it runs this code to check the scores.
    average = sum(scores) / len(scores)
    highest = max(scores)
    
    # Count how many scores are strictly above the average using a loop
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1

    # This code is to create a NEW list sorted highest-to-lowest using sorted() to preserve original order
    sorted_scores = sorted(scores, reverse=True)

    # Print the full report
    print(f"{name}: {scores}")
    print(f"  Average: {average:.2f}")
    print(f"  Highest: {highest}")
    print(f"  Scores above average: {above_count}")
    print(f"  Sorted (highest to lowest): {sorted_scores}")

else:
    # Step 4: The student is not found in the database the system runs this code to add them in.
    print(f"{name} is not in the grade book.")
    choice = input(f"Would you like to add {name}? Enter Y or N: ")

    if choice.upper() == "Y":
        raw_scores = input(f"Enter {name}'s scores, separated by commas: ")

        # INLINE COMMENT: split() yields a list of strings, so we loop through 
        # and convert each piece to an int before performing math operations.
        pieces = raw_scores.split(",")
        scores = []
        for p in pieces:
            scores.append(int(p.strip()))

        # Add the new student to the gradebook dictionary
        gradebook[name] = scores

        print(f"{name} added!")
        
        # Run the exact same report logic for the newly added student
        average = sum(scores) / len(scores)
        highest = max(scores)
        
        above_count = 0
        for s in scores:
            if s > average:
                above_count = above_count + 1

        sorted_scores = sorted(scores, reverse=True)

        print(f"{name}: {scores}")
        print(f"  Average: {average:.2f}")
        print(f"  Highest: {highest}")
        print(f"  Scores above average: {above_count}")
        print(f"  Sorted (highest to lowest): {sorted_scores}")