number=list(input("enter the numbers sepearted by ,").split( ","))
largest=number[0]
for i in number:
    if i>largest:
        largest=i
print("largest number is",largest) 