#Electricity Bill 
a=int(input("Enter the Units:"))
if(a<=100):
    n1= a*2
    print("Bill amount:",n1)
elif(a>=101 and a<=200):
    n2= (a-100)*3 + (100*2)
    print("Bill amount:",n2)
elif(a>200):
    n3= (a-100)*5 + (100*2)
    print("Bill amount:", n3)
else:
    print("Invalid")
    
    
