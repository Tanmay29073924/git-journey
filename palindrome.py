number=int(input("enter a number:"))
reverse =int(str(number)[::-1])
if number==reverse:
    print(number,"is a palindrome")
else:
    print(number,"is not a palindrome")