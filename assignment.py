def student():
    name = input("Enter student name: ")
    marks = []
    
    for i in range(1, 4):
        mark = float(input(f"Enter mark for subject {i}: "))
        marks.append(mark)
    
    return name, marks


def average(marks):
    return sum(marks) / len(marks)


def grade(avg):
    if avg >= 70:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


def result(students):
    print("\n STUDENT RESULTS ")
    print("{:<20} {:<10} {:<10}".format("Name", "Average", "Grade"))
   
    
    for student in students:
        print("{:<20} {:<10.2f} {:<10}".format(student["name"], student["average"], student["grade"]))



# Main part
def main():
    students = []
    
    while True:
        name, marks = student()
        avg = average(marks)
        grd = grade(avg)
        
        students.append({
            "name": name,
            "average": avg,
            "grade": grd
        })
        
        more = input("Do you want to add another student? (yes/no): ").lower()
        if more != "yes":
            break
    
    result(students)


# Run the program
main()
