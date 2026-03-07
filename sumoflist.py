list= list(input("Enter the list of numbers separated by space: ").split())
sum=0
for i in list:
    sum=sum+int(i)
print("The sum of the list is: ",sum)