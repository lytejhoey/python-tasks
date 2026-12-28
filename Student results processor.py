# Student results processor
def student_results(student_name,*test_scores,**student_info):
    average= sum(test_scores)/len(test_scores)
    return student_name, average, student_info

student_name=input("Enter you name:")
Student_School=input("Enter your School:")
Class=input("Enter your Class:")
Subject_Comb=input("Enter your Subject Combination:")

student_results_info=student_results(student_name, 20,90,89,67, School=Student_School, Class= Class, Subject=Subject_Comb)

Name= student_results_info[0]
Average=student_results_info[1]
Student_School=student_results_info[2]["School"]
Student_Class=student_results_info[2]["Class"]
Student_Subject_Combination=student_results_info[2]["Subject"]

print("Name:",Name)
print("Average:",Average)
print("School:",Student_School)
print("Class:",Student_Class)
print("Subject_Combination:",Student_Subject_Combination)

