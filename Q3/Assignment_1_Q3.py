#Pralad Raya (400417)



#function to calculate grade method naame is  calculate_grade
def calculate_grade(score):
    if score >= 85:
        return "HD"
    elif score >= 75:
        return "D"
    elif score >= 65:
        return "C"
    elif score >= 50:
        return "P"
    else:
        return "F"


# Get valid number of students from user
while True:
    try:
        n = int(input("Please enter the number of  students? "))
        if 3 <= n <= 10:
            break
        print("Enter a number between 3 and 10.")
    except ValueError:
        print("Please enter a valid number.")

#declareing empty list to store students data
students = []

# Input student names and scores
for i in range(1, n + 1):
    name = input(f"Student {i} name: ").strip()

    while True:
        try:
            score = int(input(f"{name}'s score: "))
            if 0 <= score <= 100:
                break
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

    students.append({"name": name, "score": score})


# Calculate total, average, highest, and lowest scores
total = sum(s["score"] for s in students)
average = total / n

highest = max(students, key=lambda s: s["score"])
lowest = min(students, key=lambda s: s["score"])


# print results like showing name, score and grade for each student, average score, highest and lowest score with names
print("\nResults:")
for s in students:
    grade = calculate_grade(s["score"])
    print(f"{s['name']}: {s['score']} ({grade})")

print(f"Average score: {average:.2f}")
print(f"Highest: {highest['name']} ({highest['score']})")
print(f"Lowest: {lowest['name']} ({lowest['score']})")