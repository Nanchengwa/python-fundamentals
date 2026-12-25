zcas_scale = {"A+": 2.5, "A": 2.0, "B+": 1.5, "B": 1.0, "C+": 0.5, "C": 0.0}
gpa_scale = {"A+": 4.0, "A": 4.0, "B+": 3.5, "B": 3.0, "C+": 2.5, "C": 2.0}
my_grades = []
possible_grades = ["A+", "A", "B+", "B", "C+", "C"]

def calculate_grades(grades_list):
    total_zcas = 0
    total_gpa = 0
    for grade in grades_list:
        total_zcas += zcas_scale[grade]
        total_gpa += gpa_scale[grade]
    gpa = round(total_gpa / len(grades_list), 2)
    return total_zcas, gpa

count = 1
while True:
    result = input(f"Enter your {count} grade: ").upper()
    if result not in possible_grades:
        print("Enter a valid grade")
    if result in possible_grades:
        my_grades.append(result)
        count += 1
        answer = input("Would you like to enter another grade? ").upper()
        if answer == "YES":
            continue
        else:
            break

zcas_points, final_gpa = calculate_grades(my_grades)
print(f"ZCAS points: {zcas_points} | GPA: {final_gpa}")
