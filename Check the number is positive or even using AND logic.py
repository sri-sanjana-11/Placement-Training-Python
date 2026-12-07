#Check the number is positive or even using AND logic
a= int(input("Enter the number"))
if(a>0 and a%2==0):
    print("The number is even and Positive")
elif(a<0 and a%2==1):
    print("The number is Odd and Negative")
elif(a<0):
    print("The number is negative")
elif(a%2==1):
    print("The number is Odd")
else:
    print("The Number is Invalid")
