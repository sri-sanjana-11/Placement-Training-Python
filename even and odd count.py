n=int(input("Enter the number:"))
e=0
o=0
while n>0:
    y=n%10
    if y%2==0:
        e=e+1
    else:
        o=o+1
    n=n//10
print("odd:",o)
print("Even:",e)
