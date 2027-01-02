scale = {"A+": 4.0,
         "A": 4.0,
         "B+": 3.5,
         "B": 3.0,
         "C+": 2.5,
         "C": 2.0}

class ZCASStudent:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade.upper())

    def get_gpa(self):
        if len(self.grades) == 0:
            print(f"{self.name}, it seems you do not have any grades available")
        else:
            total = 0.0
            for grade in self.grades: 
                total += scale[grade]             
                gpa = total / len(self.grades)
        print(f"{self.name}, your GPA is {gpa:.2f}")

cherki = ZCASStudent("Cherki", 202603467)
cherki.add_grade("A")
cherki.add_grade("A")
cherki.add_grade("B+")
cherki.add_grade("B+")
cherki.get_gpa()
