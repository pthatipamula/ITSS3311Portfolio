# A4 — Student Grade Book Lookup

## What it does
You type in a student's name and the program checks if they're already in the grade book (which is a Python dictionary). If they are, it shows their scores, the average, the highest score, how many scores are above average, and a sorted version of the list. If the student isn't found, it asks if you want to add them, you type in their scores separated by commas and it runs the same report.

## How to run it
Make sure you have Python 3 installed, then open a terminal in this folder and run:
```
python gradebook.py
```

## Screenshot


## Discussion prompt
**What is an upsert, and why do databases use it instead of separate create and update steps?**

An upsert is an action that the database performs to verify if a record already exists. If the record already exists, then it gets updated, otherwise it gets created. My program is doing something very similar, as it first checks the system for a student before creating an entry, if the student was not already found. An upsert has benefits because it avoids duplication in data entry which sometimes may happen when multiple users add the same data concurrently. The upsert process combines two operations into one. Searching and then adding a record. Using an upsert makes data entry processes more consistent and keeps the database free of unnecessary data. Salesforce, for instance, utilizes upserts when they import contact details in order to prevent unnecessary duplication of contact data.

## Note on AI use
The entire code was written by me and there was no AI use in my code. The AI use was mainly in the debugging process of writing the code.
