print("Welcome to the Enrollment System!")

name = input("Full Name: ")
address = input("Address: ")
age = input("Age: ")

courses = ["BSIT", "BSCS", "BSCPE"]
print("\nAvailable Courses:")
for i, c in enumerate(courses, 1): print(f"{i}. {c}")

course_choice = int(input("Select course number: "))
selected_course = courses[course_choice - 1]

subjects = ["Math", "Networking", "Programming"]
selected_subjects = []

print("\nAvailable Subjects:")
for i, s in enumerate(subjects, 1): print(f"{i}. {s}")

count = int(input("How many subjects to enroll?	"))
for i in range(count): choice =int(input("Select subject number: "))

selected_subjects.append(subjects[choice - 1])

rate = 1500
total = rate * len(selected_subjects)

print("\n=== ENROLLMENT SUMMARY ===")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("Course:", selected_course)
print("Subjects:", ",".join(selected_subjects))
print("Total Payment: PHP", total)
