name = [("chanda", 82), ("Mutale", 45), ("Bwalya", 60)]
def group_by_grades(students):
    x = []
    y = []   
    results = {"Pass": x,
               "Fail": y}
    for student_name, score in students:
        if score >= 50:
            x.append(student_name)
        else:
            y.append(student_name)
    return results

print(group_by_grades(name))       
     