#Find GCD of a Number
n = int(input("Enter a number A: "))
m = int(input("Enter a number B: "))
a=0
for i in range(1, m+1):
    if (n%i == 0) and (m%i==0):
            a=i
print("GCD:",a)

