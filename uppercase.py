word= input("enter a word to convert to uppercase without using the upper() method: ")
uppercase_word = ""
for char in word:
    if 'a'<=char<='z':
        uppercase_char=chr(ord(char)-32)
    else:        uppercase_char=char
    uppercase_word+=uppercase_char  
print("The uppercase version of the word is:", uppercase_word)
