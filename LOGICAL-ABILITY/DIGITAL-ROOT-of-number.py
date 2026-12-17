#1 FIND THE DIGITAL ROOT OF THE NUMBER
a=int(input())

while a>=10:
    list1=list(map(int,str(a)))
    root_sum=0

    for i in range(0,len(list1)):
        digit=list1[i]
        root_sum=root_sum+digit
        a=root_sum
print(a)


#2 REMOVE SPECIFIC ELEMENT FROM AN ARRAY