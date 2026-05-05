class Student:
    def __init__(self, name, grade, school_name):
        self.name = name
        self.grade = grade
        self.school_name = school_name

    def get_name(self):
        return self.name
    
    def set_grade(self, new_grade):
        self.grade = new_grade
        return self.grade

    def show_details(self):
        print("I am {} from {} in grade {}.".format(self.name, self.school_name, self.grade))

student1 = Student("Alex", 10, "Greenwood High")

student1.show_details()

