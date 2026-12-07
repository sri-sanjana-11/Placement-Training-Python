#Divisiblity of 3 and 5
a=int(input("Enter the Number:"))
if(a%3==0 and a%5==0):
    print("It is divisible by both 3 and 5")
elif(a%3==0):
    print("It is divisible by 3")
elif(a%5==0):
    print("It is divisible by 5")   
else:
    print("Not divisible by 3 and 5")
