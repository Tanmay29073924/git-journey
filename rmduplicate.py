list=list(input("Enter the list of numbers separated by space: ").split())
newlist=[]
for i in list:
    if i not in newlist:
        newlist.append(i)
print("The list after removing duplicates is: ",newlist)
