# Class Variable
class Student():
    name = input('Enter your name: ')
    age = 12
    schoolclass = '1st(highschool)'
    ClassTeacher = 'Priya'

    #Class Function 
    def show_details(self):
        print("The Students Names are:")
        print('Name :',self.name)
        print('Age :',self.age)
        print('Class :',self.schoolclass)
        print('Teacher :',self.ClassTeacher)



print(f"Age of student is :{Student.age}")