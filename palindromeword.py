word=input("enter a word to reverse")
reverse=word[::-1]
print("reverse of the word is",reverse)
if word==reverse:
    print("the word is palindrome")
else:
    print("the word is not palindrome")