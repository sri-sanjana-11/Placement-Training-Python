#Discount calculator
a=int(input("Enter the amount:"))
if(a<=0):
    print("Invalid Amount")
elif(a>=10,000):
    discount= a*(20/100)
    Total= a-discount
    print("Final Price:", Total)
elif(a>=5,000):
    dicount= a*(10/100)
    Total= a-discount
    print("Final Price:", Total)
else:
    print("No discount")
