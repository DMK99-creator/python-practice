# Data types
a = 9           #int
b = 3.15        #float
c = 1+2j        #complex
d = "Hello"     #string
m = d.upper()   #converts string to upper case
print(m)
print(d.upper)
e = 'True'      #string
n = e.lower()   #converts string to lower case
print(n)
print(e.lower)
f = "1234"      #string
g = '4567'      #string
h = True        #boolean data type has only two values True or False
i = False       #boolean data type has only two values True or False
#boolean data type used to handle logic and decision making in programs
#boolean data type is case sensitive-1st Letter is always capital
j = None        #NoneType
k = ""          #string - blank string
l = " "         #string - space string
o = 10

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))
print(type(h))
print(type(i))
print(type(j))
print(type(k))
print(type(l))
print(type(o))
#print(len(a))       #len() function is not used for integer
#print(len(b))       #len() function is not used for float
#print(len(c))       #len function is not used for complex
print(len(d))
print(len(e))
print(len(f))
print(len(g))
#print(len(h))       #len function is not used for boolean
#print(len(i))       #len function is not used for boolean
#print(len(j))       #'NoneType' has no len()
print(len(k))
print(len(l))
print(a.bit_length())    #returns number of bits required to represent the integer in binary
#print(b.bit_length())   #float object has no attribute 'bit_length
print(o.bit_length())    #returns number of bits required to represent the integer in binary