#Case conversions
text = "python PROGRAMMING"
print("Uppercase:", repr(text.upper()))
print(f"Uppercase: {text.upper()}") #format string version

print("Lowercase:", repr(text.lower()))
print(f"Lowercase: {repr(text.lower())}") #format string version

search = " programming  ".lower().strip()
data = " Programming".lower().strip()
print("Case sensitive comparison:", data == search)
print(f"Case sensitive comparison: {data == search}")