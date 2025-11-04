# OOP 
# ____________________________________-
#  ____________________________________-


class Person:
    def __init__(self, name, surname): 
        self.name = name
        self.surname = surname 
    
    def full_name(self):
        return f"{self.name} {self.surname}"


#  ____________________________________-

class Teacher(Person):
    def __init__(self, name, surname, degree):
        super().__init__(name, surname)
        self.degree = degree 

    def show_info(self):
        print(f"{self.full_name} {self.degree}")
    
class Student(Person):
    def __init__(self, name, surname, grade):
        super().__init__(name, surname)
        self.grade = grade 



#  ____________________________________-
#  ____________________________________-

class Course: 
    def __init__(self,name, teacher_id):
        self.name = name 
        self.teacher_id = teacher_id 