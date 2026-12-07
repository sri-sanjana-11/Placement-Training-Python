n=int(input("Enter the number:"))
t=0
while n>0:
    d=n%10
    t=t+d*d*d
    n=n//10
print(t)
