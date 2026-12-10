# A4 — Student Grade Book Lookup

## What it does
You type in a student's name and the program checks if they're already in the grade book (which is a Python dictionary). If they are, it shows their scores, the average, the highest score, how many scores are above average, and a sorted version of the list. If the student isn't found, it asks if you want to add them, you type in their scores separated by commas and it runs the same report.

## How to run it
Make sure you have Python 3 installed, then open a terminal in this folder and run:
```
python gradebook.py
```

## Screenshot
![Gradebook Lookup Screenshot](screenshot.png)

## Discussion prompt
**What is an upsert, and why do databases use it instead of separate create and update steps?**

An upsert checks whether a record already exists in a database—updating it if found or creating a new one if missing—rather than running two separate operations. My grade book follows this exact pattern by searching the dictionary for a student before either displaying their scores or creating a new entry. In the real world, CRMs like Salesforce use upserts during bulk contact imports to prevent duplicate customer records when multiple team members upload data.

## Note on AI use
The entire code was written by me and there was no AI use in my code. The AI use was mainly in the debugging process of writing the code.
