#profit or loss calculator
cp= int(input("Enter the Cost Price: "))
sp= int(input("Enter the Selling Price: "))
if(cp>sp):
    print("Loss:", cp-sp)
elif(sp>cp):
    print("Profit:", sp-cp)
elif(sp==cp):
    print("NO Profit/Loss")
else:
    print("Invalid")
