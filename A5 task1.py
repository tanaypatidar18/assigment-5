def student_marks_lookup():

    marks = {
        "Tanay": 85,
        "pranay": 90,
        "jay": 78,
        "garvit": 92
    }

    name = input("Enter the student's name: ").strip()

    if name in marks:
        print(f"{name}'s marks: {marks[name]}")
    else:
        print(f"Student '{name}' not found in the record.")

if __name__ == "__main__":
    student_marks_lookup()







