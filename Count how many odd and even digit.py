#Count how many odd and even digit
n=int(input("Enter the Number:"))
o=0
e=0
t=n
while(n>0):
    d=n%10
    if(d%2==0):
        e+=1
    else:
        o+=1
    n=n//10
print("Even Digit:",e)
print("Odd Digit:",o)
 
