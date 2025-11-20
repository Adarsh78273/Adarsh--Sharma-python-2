import csv
import statistics
# Task 1: Project Setup and initialization
def welcome():
   
    print("         GRADEBOOK ANALYZER CLI         ")
    
    print("1. Enter student data manually")
    print("2. Load data from CSV file")
    print("3. Exit")

# Task 2: Data Input or CSV Import

def main_input():
    marks = {}
    n = int(input("Number of students do you want to enter? "))
    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        score = float(input(f"Enter marks for {name}: "))
        marks[name] = score
    return marks

def load_csv():
    marks = {}
    file_name = input("Enter CSV filename (e.g., students.csv): ")
    try:
        with open(file_name, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = row['Name']
                score = float(row['Marks'])
                marks[name] = score
        print("5 CSV file loaded successfully.")
    except FileNotFoundError:
        print("Error loading file! check details and format.")
    return marks

# Task 3: Statistical Functions  

def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    return max(marks_dict.values())

def find_min_score(marks_dict):
    return min(marks_dict.values())

# Task 4: Grade Assignment

def assign_grades(marks_dict):
    grades = {}
    for name, score in marks_dict.items():
        if score >= 90:
            grades[name] = "A"
        elif score >= 80:
            grades[name] = "B"
        elif score >= 70:
            grades[name] = "C"
        elif score >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades

def grade_distribution(grades_dict):
    counts = {"A":0, "B":0, "C":0, "D":0, "F":0}
    for grade in grades_dict.values():
        counts[grade] += 1
    return counts

# Task 5: Pass/Fail Filter

def pass_fail_lists(marks_dict):
    passed_students = [name for name, score in marks_dict.items() if score >= 40]
    failed_students = [name for name, score in marks_dict.items() if score < 40]
    return passed_students, failed_students

# Task 6: Display Results

def display_results(marks_dict, grades_dict):
   
    print("              GRADE REPORT              ")
  
    print(f"{'Name':<15}{'Marks':<10}{'Grade':<5}")
   
    for name in marks_dict:
        print(f"{name:<15}{marks_dict[name]:<10}{grades_dict[name]:<5}")
    

    avg = calculate_average(marks_dict)
    med = calculate_median(marks_dict)
    mx = find_max_score(marks_dict)
    mn = find_min_score(marks_dict)
    print(f"Average Marks: {avg:.2f}")
    print(f"Median Marks: {med}")
    print(f"Highest Marks: {mx}")
    print(f"Lowest Marks: {mn}\n")

    grade_dist = grade_distribution(grades_dict)
    print("Grade Distribution:")
    for grade, count in grade_dist.items():
        print(f"{grade}: {count} students")

    passed, failed = pass_fail_lists(marks_dict)
    print(f"\n Passed ({len(passed)}): {', '.join(passed)}")
    print(f" Failed ({len(failed)}): {', '.join(failed)}\n")


# Bonus: Save to CSV

def save_to_csv(marks_dict, grades_dict):
    file_name = "gradebook_output.csv"
    with open(file_name, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Marks", "Grade"])
        for name in marks_dict:
            writer.writerow([name, marks_dict[name], grades_dict[name]])
    print(f" Results saved to {file_name}")

# Main Program Loop

def main():
    while True:
        welcome()
        choice = input("Enter your option: ")

        if choice == '1':
            marks = main_input()
        elif choice == '2':
            marks = load_csv()
            if not marks:
                continue
        elif choice == '3':
            print("Exiting GradeBook . Goodbye!")
            break
        else:
            print(" Invalid choice. Please try again.")
            continue

        grades = assign_grades(marks)
        display_results(marks, grades)

        save = input("select your choice(yes/no): ").lower()
        if save == 'yes':
            save_to_csv(marks, grades)

        again = input("\nselect your choice(yes/no): ").lower()
        if again != 'yes':
            print("Thank you for using Grade Book ! ")
            break

# Run Program
if _name_ == "_main_":
    main()
