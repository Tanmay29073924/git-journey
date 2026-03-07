list= list(input("Enter the list of numbers separated by space to sort without using sort function: ").split())
for i in range(len(list)):
    for j in range(i+1,len(list)):
        if list[i]>list[j]:
            list[i],list[j]=list[j],list[i]
print("The sorted list is: ",list)
