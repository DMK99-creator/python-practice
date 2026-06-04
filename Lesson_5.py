
import sys      #Import the sys module to use sys.exit()

are_you_student = input("Are you a student (yes/no): ")
if are_you_student.lower() == "no":
    print("You must be student to proceed")
    sys.exit()
elif are_you_student.lower() != "yes":
    print("Invalid input. Assuming you not a student.")
    sys.exit()
    

name = input("Enter your Name: ")
age = input("Enter your Age: ")
height = input("Enter your Height: ")
country = input("Enter your Country: ") 

print("Age =", age, type(age))#, age.bit_length())
print("Height =", height)
print("Name =", name)
print("Country =", country)
print("Are you a student =", are_you_student)

print("Hi I'm", name +".", "I'm", age, "years old and my height is", height +".", "I'm a student from",country)

