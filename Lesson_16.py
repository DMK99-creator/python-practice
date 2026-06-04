#Search Functions

phone = "+91-860-856-2829"
print(phone.startswith("+91"))
print(phone.find("-"))
print(phone[4:])
print(phone[phone.find("-"):])
print(phone[phone.find("-")+1:])


email = "manoj@gmail.com"
print(email.endswith("@gmail.com"))
 #True because email ends with @gmail.com
print("@" in email) #True because @ is present in email

file = "Lesson_17.py"                     
print(file.endswith(".csv")) #False because file ends with .py not .csv
url = "https://www.api.company.com/v1/data/users"
print(url.startswith("https://")) #True because url starts with https://
print("api" in url) #True because api is present in url
print(url.find("/v1/")) #finds the position where /v1/ starts in the url
print(url[url.find("/v1/"):]) #slices the url from the position where
print("used" in url) #False because used is not present in url
