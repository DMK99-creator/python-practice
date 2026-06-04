#Indecies and Slicing

text = "PythonProgramming"
print(text[0])      # prints 'P'
print(text[6])      # prints 'n'
print(text[-1])     # prints 'g'
print(text[-5])     # prints 'm'
print(text[0:6])    # prints 'Python'
print(text[6:16])   # prints 'Programming'

date_str = "1992-05-10"
year = date_str[0:4]
month = date_str[5:7]  
day = date_str[-2:]
print(date_str[:4])
print("Year:",year)
print("Month:",month)
print("Day:",day)

message = "Hello, welcome to Python programming!"
print(message[0:4])     # prints the first word
print(message[7:14])    # prints the 8th character
print(message[15:])     # prints from the 16th character to the end
print(message[:5])      # prints the first 5 characters
print(message[-1])      # prints the last character
print(message[-5])      # prints the 5th character from the end