#ATM Widthdrawal system
a=int(input("Enter the Pin:"))
b=int(input("Enter the amount:"))
c=5000
d=1234
if (a==d):
    print("Correct Pin")
    if(b>=0 and b<=c):
        balance= c-b
        print("Widrawal Successful")
        print("Balance:", balance)
    elif(a!=d):
        print("wrong Pin")
    elif(b>c):
        print("Insufficient balance")
else:
    print("Transaction Failed")

      
