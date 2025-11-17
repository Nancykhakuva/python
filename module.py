# main.py
# Using the Student class from the student module

from student import Student

# Creating a student object
def student():
    name = input("Enter student name: ")
    reg_no = input("Enter registration number: ")

    marks = []
    for i in range(3):
        mark = float(input(f"Enter mark {i+1}: "))
        marks.append(mark)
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
        avg =avg (marks)
        grd = marks(avg)
        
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


# Create object from module
#student1 = Student(std.name, std.reg_no, std.marks)

# Display data
#print("\n--- STUDENT DETAILS ---")
#student1.display_details()
