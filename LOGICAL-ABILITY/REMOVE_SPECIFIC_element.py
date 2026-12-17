#REMOVE SPECIFIC ELEMENT FROM AN ARRAY
nums=list(map(int,input().split()))
n=int(input())
k=0
for i in nums:
    if i!=n:
        k+=1    
print(k)