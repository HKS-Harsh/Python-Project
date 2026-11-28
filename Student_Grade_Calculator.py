def calculate_total(marks):
    return sum(marks)

def calculate_percentage(total):
    return total / 5

def calculate_grade(percentage):
    if percentage>=85:
        return "A"
    elif percentage>=70:
        return "B"
    elif percentage>=55:
        return "C"
    elif percentage>=40:
        return "D"
    else:
        return "F"

while True:
    name = input("Enter student name: ")
    marks = []

    for i in range(5):
        mark = input(f"Enter marks for subject {i + 1}: ")

        while not mark.isdigit() or int(mark) < 0 or int(mark) > 100:
            print("Invalid marks. Enter a number between 0 and 100.")
            mark = input(f"Enter marks for subject {i + 1}: ")

        marks.append(int(mark))

    total = calculate_total(marks)
    percentage = calculate_percentage(total)
    grade = calculate_grade(percentage)

    if percentage>=40:
        result = "Pass"
    else:
        result = "Fail"

    print()
    print("Student Result:")
    print("Name:", name)
    print("Total:", total)
    print("Percentage:", percentage, "%")
    print("Grade:", grade)
    print("Result:", result)

    print()
    another = input("Another student? (y/n): ")

    if another.lower()!="y":
        break
