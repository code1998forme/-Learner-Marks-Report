# Learner Marks Report
# This program records marks and displays a learner report.

# 1. Import the required modules
import platform
from array import array

# 2. Display platform details
print("===== PLATFORM DETAILS =====")
print("Operating System:", platform.system())
print("Processor:", platform.processor())

# 3. Ask for the learner's full name
full_name = input("\nEnter learner's full name: ")

# Clean the name by removing extra spaces and using title case
full_name = " ".join(full_name.split()).title()

# Display the learner's initials
initials = "".join(word[0] for word in full_name.split())
print("Learner's Name:", full_name)
print("Initials:", initials)

# 4. Store subject names in a tuple
subjects = ("Maths", "English", "Science",
            "History", "Computers")

# 5. Ask for one mark per subject and store marks in a list
marks = []

print("\n===== ENTER MARKS =====")

for subject in subjects:
    while True:
        try:
            mark = float(input(f"Enter mark for {subject} (0-100): "))
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Please enter a mark between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")

# 6. Calculate the results
total = sum(marks)
average = round(total / len(marks), 2)
highest = max(marks)
lowest = min(marks)

# Use a boolean to determine whether the learner passed
passed = average >= 50

# 7. Use a set to show unique marks
unique_marks = set(marks)

# 8. Store marks in an array
marks_array = array("f", marks)

# 9. Store the report details in a dictionary
report = {
    "name": full_name,
    "marks": dict(zip(subjects, marks)),
    "average": average,
    "passed": passed
}

# 10. Display the final report
print("\n===== LEARNER REPORT =====")
print("Name:", report["name"])
print("Initials:", initials)
print("Subject Marks:", report["marks"])
print("Total:", total)
print("Average:", report["average"])
print("Highest Mark:", highest)
print("Lowest Mark:", lowest)
print("Passed:", report["passed"])
print("Unique Marks:", unique_marks)
print("Marks Array:", marks_array)

# Display the data types
print("\n===== DATA TYPES =====")
print("Name type:", type(full_name))
print("Mark type:", type(marks[0]))
print("Average type:", type(average))
print("Passed type:", type(passed))

print("\nReport completed successfully!")