#sum of digits
n=int(input("Enter the Number:"))
r=0
t=n
while(n>0):
    d=n%10
    r=r+d
    n=n//10
print("Sum:",r)
