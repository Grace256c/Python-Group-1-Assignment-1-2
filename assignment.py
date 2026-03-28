# GROUP 1
#1. Grace Nakiyemba
#2. Tisha Patience Malongo
#3. Omali Stena Vicky
#4. Nabumba Stacy



# user details
name = input("Enter your name: ")
school = input("Enter your school: ")
programme = input("Enter your programme: ")
subject = input("Enter the subject: ")

# grade
grade = float(input("Enter your grade: "))

# performance
if 0 <= grade < 60:
    performance = "Pass"
elif 60 <= grade < 75:
    performance = "Good"
elif 75 <= grade < 85:
    performance = "Excellent"
elif grade >= 85:
    performance = "Exceptional"
else:
    performance = "Invalid grade"

# results
print("\n STUDENT REPORT ")
print("Name:", name)
print("School:", school)
print("Programme:", programme)
print("Subject:", subject)
print("Grade:", grade)
print("Performance:", performance)