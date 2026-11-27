def calculate_grade(marks):
    """Return the grade for marks between 0 and 100."""
    if marks < 0 or marks > 100:
        return "Invalid Marks"
    if marks >= 90:
        return "A"
    if marks >= 75:
        return "B"
    if marks >= 60:
        return "C"
    if marks >= 40:
        return "D"
    return "Fail"


if __name__ == "__main__":
    try:
        student_marks = int(input("Enter student marks (0-100): "))
        print("Grade:", calculate_grade(student_marks))
    except ValueError:
        print("Please enter a whole number.")
