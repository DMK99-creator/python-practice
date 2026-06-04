#formatting strings in python: f-strings
name = "Anu"
age = 52
is_married = True
print("My name is ", name, " and I am ", age, " years old. Married:", is_married,".")  
print("My name is " + name + " and I am " + str(age) + " years old. Married: " + str(is_married) + ".")
print(f"My name is {name} and I am {age} years old. Married: {is_married}.")

print(f"2 + 2 = {2 + 2}")
#you can print expressions inside f-strings
print(f"5 multiplied by 3 = {5 * 3}")
print(f"{{This is Manoj}}")  
# to print curly braces use double curly braces
