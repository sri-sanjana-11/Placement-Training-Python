#Divisiblity of 2 or 7
a=int(input("Enter the Number:"))
if(a%2==0 or a%7==0):
    print("Number is Valid")
elif(a%2==0):
    print("It is divisible by 2")
elif(a%7==0):
    print("It is divisible by 7")   
else:
    print("Number is Invalid")
