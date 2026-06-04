#Stripping whitespaces
text = "   Hello, World!   "   
print("Original text:", repr(text))

stripped_text = text.strip()
print("Stripped text:", repr(stripped_text))

text_lstrip = text.lstrip()
print("Left Stripped text:", repr(text_lstrip))

text_rstrip = text.rstrip() 
print("Right Stripped text:", repr(text_rstrip))
 
text1 = " Engineering"
print(len(text1))
print(len(text1.strip()))
print(len(text1) == len(text1.strip()))
nr_of_spaces = len(text1) - len(text1.strip())
is_clean = len(text1) == len(text1.strip())
print("Nr of spaces in data:", nr_of_spaces)
print("Data is clean:", is_clean)
