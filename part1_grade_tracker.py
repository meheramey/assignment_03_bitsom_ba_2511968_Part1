# part1 - student grade tracker
# i am building this to clean student data, check marks and print reports


# TASK 1 - cleaning the raw student data


raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

# I will store all cleaned students in this list
student_list = []

for s in raw_students:
    # some names had extra spaces like "  ayesha SHARMA  "
    # strip() removes those spaces from start and end
    # title() fixes the casing so it becomes "Ayesha Sharma"
    name = s["name"].strip().title()

    # roll number was stored as "101" (string) but we need it as 101 (integer)
    # so using int() to convert it
    roll = int(s["roll"])

    # marks were stored as one big string like "88, 72, 95"
    # split(", ") breaks it into a list ["88", "72", "95"]
    # then int(m) converts each one to a number
    marks = [int(m) for m in s["marks_str"].split(", ")]

    # storing the cleaned version in a dictionary
    student_list.append({"name": name, "roll": roll, "marks": marks})

# now printing a profile card for each student
for s in student_list:
    # I am checking if the name is valid
    # a valid name should only have letters, no numbers or symbols
    # so splitting name into words and checking each word
    words = s["name"].split()
    valid = True
    for w in words:
        if not w.isalpha():
            valid = False

    # showing tick or cross based on result
    if valid:
        check = "✓ Valid name"
    else:
        check = "✗ Invalid name"

    # printing the card using f-string so variables go inside directly
    print("================================")
    print(f"Student : {s['name']}  {check}")
    print(f"Roll No : {s['roll']}")
    print(f"Marks   : {s['marks']}")
    print("================================")
    print()

# task also asked to print roll 103 name in caps and lowercase
# so looping through to find that student
for s in student_list:
    if s["roll"] == 103:
        # upper() makes all letters capital
        # lower() makes all letters small
        print(f"ALL CAPS  : {s['name'].upper()}")
        print(f"lowercase : {s['name'].lower()}")


# TASK 2 - Analyzing marks using loops


student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

print(f"\n--- Marks Report for {student_name} ---")

# going through each subject using index so i can access both subject and marks
for i in range(len(subjects)):
    m = marks[i]

    # checking which grade range this mark falls in
    # starting from highest so A+ is checked first
    if m >= 90:
        grade = "A+"
    elif m >= 80:
        grade = "A"
    elif m >= 70:
        grade = "B"
    elif m >= 60:
        grade = "C"
    else:
        # anything below 60 is a fail
        grade = "F"

    print(f"{subjects[i]}: {m} — {grade}")

# sum() adds all marks together
# dividing by total number of subjects to get average
# round() to keep only 2 decimal places
total = sum(marks)
avg = round(total / len(marks), 2)
print(f"\nTotal   : {total}")
print(f"Average : {avg}")

# max() gives highest mark, then finding which subject it belongs to
high = max(marks)
low = min(marks)
print(f"Highest : {subjects[marks.index(high)]} ({high})")
print(f"Lowest  : {subjects[marks.index(low)]} ({low})")

# while loop keeps running until user types done
# this simulates adding new subjects one by one
print("\n--- Add New Subjects ---")
added = 0

while True:
    sub = input("Subject name (type done to stop): ")

    # if user types done then we stop the loop
    if sub.lower() == "done":
        break

    m_input = input(f"Marks for {sub}: ")

    # wrapping in try-except so if user types letters instead of number
    # program wont crash, it will just show a warning
    try:
        m_val = int(m_input)
        # also checking that marks are within valid range 0 to 100
        if 0 <= m_val <= 100:
            subjects.append(sub)
            marks.append(m_val)
            added += 1
        else:
            print("⚠️ marks should be between 0 and 100, not adding this")
    except ValueError:
        # this runs if input was something like "abc" which cant be int
        print("⚠️ that was not a number, skipping it")

# recalculating average after new subjects were added
new_avg = round(sum(marks) / len(marks), 2)
print(f"\nSubjects added : {added}")
print(f"Updated Average: {new_avg}")



# TASK 3 - Class performance report


class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("\nName              | Average | Status")
print("----------------------------------------")

passed = 0
failed = 0
averages = []
topper = ""
top_avg = 0

for name, mlist in class_data:
    # calculating average for this student
    av = round(sum(mlist) / len(mlist), 2)
    averages.append(av)

    # if average is 60 or more then pass, else fail
    if av >= 60:
        status = "Pass"
        passed += 1
    else:
        status = "Fail"
        failed += 1

    # comparing with current top average to find topper
    # if this student has higher average, they become new topper
    if av > top_avg:
        top_avg = av
        topper = name

    # :<18 means left align with 18 spaces (for name column)
    # :^7 means center align with 7 spaces (for average column)
    print(f"{name:<18}| {av:^7} | {status}")

# printing summary below the table
class_avg = round(sum(averages) / len(averages), 2)
print(f"\nPassed       : {passed}")
print(f"Failed       : {failed}")
print(f"Topper       : {topper} ({top_avg})")
print(f"Class Avg    : {class_avg}")



# TASK 4 - Doing string operations on the essay


essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# step 1 - essay had spaces at start and end, strip() removes them
# storing in clean_essay so i can use it in all next steps
clean_essay = essay.strip()
print(f"\n1. Stripped:\n{clean_essay}")

# step 2 - title() makes first letter of every word capital
print(f"\n2. Title Case:\n{clean_essay.title()}")

# step 3 - count() counts how many times a word appears in string
# since essay is already lowercase, directly counting "python"
count = clean_essay.count("python")
print(f"\n3. python appears {count} times")

# step 4 - replace() finds every "python" and swaps it with "Python 🐍"
new_essay = clean_essay.replace("python", "Python 🐍")
print(f"\n4. Replaced:\n{new_essay}")

# step 5 - split(". ") breaks essay wherever there is a period and space
# this gives us a list of individual sentences
sent_list = clean_essay.split(". ")
print(f"\n5. Sentences:\n{sent_list}")

# step 6 - printing each sentence with a number
# enumerate starts counting from 1
print("\n6. Numbered:")
for i, sent in enumerate(sent_list, 1):
    # some sentences may not end with dot so adding it if missing
    if not sent.endswith("."):
        sent += "."
    print(f"{i}. {sent}")
