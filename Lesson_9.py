# Transformations replace()
#--------------------------
price = "$123,56885679"
print(price)
#print(price.replace(",", "."))  # removes commas from the string
price = price.replace(",", ".").replace("$", "")
print(price)


date = "17-12-2024"
date = date.replace("-", "/")
print(date)

#Convert the messy  phone number to a clean phone number
#-------------------------------------------------------
phone = "+(91) 98765-43210"
clean_phone = phone.replace("+", "").replace("(", "").replace(")", "").replace("-", "").replace(" ", "")
print(clean_phone)
#Output: 919876543210

# Join Strings using join()
#---------------------------
surname_name = "Dikkala"
first_name = "Manoj"
middle_name = "Kumar"
full_name_parts = [surname_name, first_name, middle_name]
full_name = " ".join(full_name_parts)   
  # joins first name and last name with a space in between
print(full_name)
Full_name = surname_name + " " + first_name + " " + middle_name   # alternative way using concatenation
print(Full_name)
email_parts = ["manoj", "kumar", "gmail.com"]
email = ".".join(email_parts)  
# joins email parts with a dot in between
print(email)

folder = "C:/Users/manoj/Documents"
file = "report.txt"
folder_path = folder + "/" + file
print(folder_path)
Folder_path = "/".join([folder, file])
print(Folder_path)