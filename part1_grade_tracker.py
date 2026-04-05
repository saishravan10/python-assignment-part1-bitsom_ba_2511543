def task_1_data_parsing_and_profile_cleaning():
    print("\nTASK 1 - DATA PARSING & PROFILE CLEANING")
    print("-" * 50)

    raw_students = [
        {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
        {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
        {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
        {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
        {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
    ]

    cleaned_students = []

    for item in raw_students:
        # Data Cleaning
        clean_name = " ".join(item["name"].split()).title()
        roll_int = int(item["roll"])
        marks_list = [int(m.strip()) for m in item["marks_str"].split(",")]

        # Name Validation
        is_valid = all(word.isalpha() for word in clean_name.split())
        status_icon = "✓ Valid name" if is_valid else "✗ Invalid name"

        # Store cleaned data
        student_data = {"name": clean_name, "roll": roll_int, "marks": marks_list}
        cleaned_students.append(student_data)

        # Print Profile Card
        print(f"\n{status_icon}")
        print("=" * 32)
        print(f"Student : {clean_name}")
        print(f"Roll No : {roll_int}")
        print(f"Marks   : {marks_list}")
        print("=" * 32)

    # Special processing for Roll 103
    for student in cleaned_students:
        if student["roll"] == 103:
            print(f"\nTarget Student (103): {student['name'].upper()} / {student['name'].lower()}")


def task_2_marks_analysis():
    print("\nTASK 2 - MARKS ANALYSIS")
    print("-" * 50)

    student_name = "Ayesha Sharma"
    subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
    marks = [88, 72, 95, 60, 78]

    print(f"Student Name: {student_name}\n")

    for i in range(len(subjects)):
        m = marks[i]
        if m >= 90: grade = "A+"
        elif m >= 80: grade = "A"
        elif m >= 70: grade = "B"
        elif m >= 60: grade = "C"
        else: grade = "F"
        print(f"{subjects[i]:<10} -> {m:<3} -> {grade}")

    # Calculations
    total = sum(marks)
    avg = round(total / len(marks), 2)
    
    high_idx = marks.index(max(marks))
    low_idx = marks.index(min(marks))

    print(f"\nSummary:")
    print(f"Total Marks: {total} | Average: {avg}")
    print(f"Highest: {subjects[high_idx]} ({marks[high_idx]})")
    print(f"Lowest : {subjects[low_idx]} ({marks[low_idx]})")

    # Interactive Entry
    new_count = 0
    while True:
        sub = input("\nEnter subject name (or 'done'): ").strip()
        if sub.lower() == 'done': break
        
        m_input = input(f"Enter marks for {sub}: ").strip()
        if not m_input.isdigit():
            print("Warning: non-numeric value ignored.")
            continue
        
        val = int(m_input)
        if 0 <= val <= 100:
            subjects.append(sub)
            marks.append(val)
            new_count += 1
        else:
            print("Warning: marks must be 0-100.")

    new_avg = round(sum(marks) / len(marks), 2)
    print(f"\nNew subjects added: {new_count}")
    print(f"Updated overall average: {new_avg}")


def task_3_class_performance():
    print("\nTASK 3 - CLASS PERFORMANCE SUMMARY")
    print("-" * 40)
    class_data = [
        ("Ayesha Sharma", [88, 72, 95, 60, 78]),
        ("Rohit Verma",   [55, 68, 49, 72, 61]),
        ("Priya Nair",    [91, 85, 88, 94, 79]),
        ("Karan Mehta",   [40, 55, 38, 62, 50]),
        ("Sneha Pillai",  [75, 80, 70, 68, 85]),
    ]

    print(f"{'Name':<18} | {'Average':<7} | {'Status'}")
    print("-" * 40)

    passed, failed = 0, 0
    averages = []
    topper_name = ""
    max_avg = -1

    for name, m_list in class_data:
        avg = round(sum(m_list) / len(m_list), 2)
        status = "Pass" if avg >= 60 else "Fail"
        averages.append(avg)

        if status == "Pass": passed += 1
        else: failed += 1

        if avg > max_avg:
            max_avg = avg
            topper_name = name

        print(f"{name:<18} | {avg:<7.2f} | {status}")

    class_avg = round(sum(averages) / len(averages), 2)
    print(f"\nPassed: {passed} | Failed: {failed}")
    print(f"Topper: {topper_name} ({max_avg})")
    print(f"Class Average: {class_avg}")


def task_4_string_utility():
    print("\nTASK 4 - STRING UTILITY")
    print("-" * 50)
    essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

    # 1. Strip
    clean_essay = essay.strip()
    print(f"1. Cleaned: {clean_essay}")

    # 2. Title Case
    print(f"2. Title Case: {clean_essay.title()}")

    # 3. Count (Case-insensitive because clean_essay is lowercase)
    print(f"3. 'python' count: {clean_essay.count('python')}")

    # 4. Replace
    print(f"4. Replaced: {clean_essay.replace('python', 'Python 🐍')}")

    # 5. Split
    sentences = clean_essay.split(". ")
    print(f"5. Sentences List: {sentences}")

    # 6. Numbered sentences
    print("6. Formatted Sentences:")
    for i, s in enumerate(sentences, 1):
        s = s.strip()
        if not s.endswith("."): s += "."
        print(f"{i}. {s}")

if __name__ == "__main__":
    task_1_data_parsing_and_profile_cleaning()
    task_2_marks_analysis()
    task_3_class_performance()
    task_4_string_utility()