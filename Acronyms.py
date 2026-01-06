words = input().split()
length = len(words)

first_letter = ""
index = 0
for word in range(length):
    if word == length - 1:
        first_letter = first_letter + words[word][index]
    else:
        first_letter = first_letter + words[word][index] + "."
    
print(first_letter)