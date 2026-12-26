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

    def change_details(self):
        print ("\n\nPlease update your age: ")
        self.age = int(input())

        print('\n Details updated')


print(f"Age of student is :{Student.age}")

#Creating Object 

student1 = Student()
print()

#calling method or function to get details

student1.show_details()

#calling method to change details

student1.change_details()

student1.show_details()
