#Finding Duplicate Number
a=[1,2,3,2,4,1,5]
L=len(a)
for i in range(L):
    for j in range(i+1,L):
        if (a[i]==a[j]):
            print(a[i], end=",")

