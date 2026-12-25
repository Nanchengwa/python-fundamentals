courses = {"CIT2641": "Introduction to Databases", 
           "CCS2131": "Data Structures and Algorithms", 
           "CCS2301": "Operating Systems Concepts", 
           "CCS2121": "Object-Oriented Programming", 
           "CCS2112": "Web Application Development",
           "CCS2612": "Data Communication and Computer Networks"}

def find_course(course_dict, code):
    if code in course_dict:
        return course_dict[code]
    else:
        return "course not found"

x = input("Enter the course code: ").upper()

print(find_course(courses, x))
