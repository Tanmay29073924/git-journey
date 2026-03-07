number=int(input("Enter the number :"))
factorial=1
i=1
if number<0:
    print("please enter a positive number")
elif number==0:
    print("the factorial of number is 1")
else:
    for i in range (1,number+1):
        factorial=factorial*i
print("the factorial of",number,"is",factorial)