#CHECK WHETHER TWO STRINGS ARE ANAGRAM
s= input()
t=input()

freq1={}
freq2={}

for i in s:
    if i in freq1:
        freq1[i]+=1
    else:
        freq1[i]=1


for i in t:
    if i in freq2:
        freq2[i]+=1
    else:
        freq2[i]=1

print(freq1)
print(freq2)
if freq1==freq2:
    print("ANAGRAM")
else:
    print("NOT AN ANAGRAM")
