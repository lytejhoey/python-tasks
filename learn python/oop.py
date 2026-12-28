#class Animal:
#    def __init__(self,name,age):
#        self.name=name
#        self.age=age

#    def getanimal(self):
#        print("Sound:","Bark")
#    def getanimal2(self):
#        print("Sound:","Meow")


#a=Animal("Dog",34)
#a1=Animal("Cat",24)
#print(a.name.upper())
#print(a1.name.upper())
#print(a1.age)
#a.getanimal()
#a.getanimal2()
#print(a.age)

class Students:
    def __init__(self,name,Class,grade):
        self.name=name
        self.Class=Class
        self.grade=grade

    def course(self,student_name,course_name,max_students):
        self.course_name=course_name
        self.max_students=max_students
        self.student_name=student_name
        student=[]
        if len(student)<max_students:
            student.append(student_name)
        else:
            print("You can't add anymore students!")
        print(student)
        print("Thank you !")

student_name=["Jerry","Nkalubo","Joseph","Trevor"]
student_class=["S.3","S.4","S.1","S.6"]
student_grade=[78,89,65,75]

Students(student_name,student_class,student_grade)
Students.course(student_name,"Computer Science",6)           

        

        