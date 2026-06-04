# Math
password = input("Enter your password: ")
print(len(password))   #len is length function, counts number of characters in string

if len(password) < 8:
    print("""Your Password is too short. 
          Password must be at least 8 characters""")
else:
    len(password) >= 8
    print("Your Password is", len(password), "characters Password Accepted")