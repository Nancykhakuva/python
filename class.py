
class Student:
    # constructor: creates the object
    def __init__(self,name,course,age):
        self.name=name
        self.course=course
        self.age=age
    # method: function inside a class
    def show_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        
        #creating objects
student1 = Student("Nancy", 25, "Computer Technology")
student2 = Student("Brian", 22, "Information Systems")
    
    #using object methods
student1.show_details()
student2.show_details()

#class for animals
class Animals:
    def __init__(self,name,color,gender,habitant):
        self.name=name
        self.color=color
        self.gender=gender
        self.habitant=habitant
    def show_details(self):
        print("Name:",self.name)
        print("Color:",self.color)
        print("Gender:",self.gender)
        print("Habitant:",self.habitant)
        
        name=input("Enter the name of the animal: ")
        color=input("Enter the color of the animal: ")
        gender=input("Enter the gender of the animal: ")
        habitant=input("Enter the habitant of the animal: ")
        
        animal_user=(name,color,gender,habitant)
        
        animal_user.show_details()
        
        