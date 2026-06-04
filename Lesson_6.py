#String Functions

name = "Manoj"
print(type(name))

age = input("Enter your age: ")
print(type(age))
print("Your age is " + str(age))
print("Your age is", age)
age = str(age)
age = age + "5"     #If this to happen you've to define age as string  
#so result is 255 not 30
#age is a string now, and you can concatenate not add, 
print(age)
age = int(age)
age += 5
print(age)



