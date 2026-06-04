#Transforming Strings
#split()

stamp = "2024-12-17 10:30:45"
stamp_parts = stamp.split(" ")
print(stamp_parts)
date = stamp_parts[0]
time = stamp_parts[1]
print("Date:", date)
print("Time:", time)

text = """Python is easy to learn. 
Python is popular & powerful. 
Many people love using Python."""
words = text.split(" ")
print(words)
# splits the text into a list of words using space as the delimiter

sentences = text.split(". ")
print(sentences)
sentence0 = sentences[0]
print(sentence0)
sentence1 = sentences[1]
print(sentence1)
sentence2 = sentences[2]
print(sentence2)
# splits the text into a list of sentences using period and space as the delimiter
# You can specify any delimiter you want
