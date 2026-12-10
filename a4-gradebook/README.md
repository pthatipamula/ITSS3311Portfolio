# A4 — Student Grade Book Lookup

## What it does
You type in a student's name and the program checks if they're already in the grade book (which is a Python dictionary). If they are, it shows their scores, the average, the highest score, how many scores are above average, and a sorted version of the list. If the student isn't found, it asks if you want to add them — you type in their scores separated by commas and it runs the same report.

## How to run it
Make sure you have Python 3 installed, then open a terminal in this folder and run:
```
python gradebook.py
```

## Screenshot
![gradebook running](screenshot.png)

## Discussion prompt
**What is an upsert, and why do databases use it instead of separate create and update steps?**

An upsert is when a database checks if a record already exists and either updates it or inserts a new one, all in one operation. It's basically what my program does — look up the student first, and only create a new entry if they're not already there. Databases use upserts because doing a separate lookup and then a separate insert creates a gap where two users could try to add the same record at the same time, which causes duplicates. Upserts handle that in one step so there's no chance of a conflict, which is why CRMs like Salesforce use them when importing contact lists.

## Note on AI use
I used Claude for hints while debugging and to help write this README. The actual Python code is my own work from class.
