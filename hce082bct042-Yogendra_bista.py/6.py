name = input("enter name of student :")
roll = int(input("roll no of student : "))
marks = float(input("marks of student : "))
    
student = {
    
    "name":name,
    "roll":roll,
    "marks":marks,
}
    
print("\nstudent Details:")
for key, value in student.items():
    print(f"{key}:{value}")
    
