# student.py
# This module contains a Student class

class Student:
    def __init__(std, name, reg_no, marks):
        std.name = name
        std.reg_no = reg_no
        std.marks = marks

    def calculate_average(std):
        return sum(std.marks) / len(std.marks)
    
    def grade(avg):
        if avg>= 70:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"
    
    

    def display_details(std):
        print("Student Name:", std.name)
        print("Registration No:", std.reg_no)
        print("Marks:", std.marks)
        print("Average:", round(std.calculate_average(), 2))
