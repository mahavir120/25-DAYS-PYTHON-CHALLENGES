# starting oops using python
# class signature using an empty class
class Hello:
    pass 


class Student:
    name="coding master"


student=Student() 
print(student.name)  



# class with init methon also known as constructor

class Teacher:
    def __init__(self, name,age, subjects):
        self.name=name
        self.age=age
        self.subjects=subjects



 # creating object of teacher class


teacher = Teacher("mahavir", 28,"python")
print(teacher)
print(teacher.name)       
        
