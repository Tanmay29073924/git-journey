word=input("enter a word to count frequency of characters")
frequency={}
for letter in word:
    if letter in frequency:
        frequency[letter] += 1
    else:
        frequency[letter] = 1
print(frequency)    