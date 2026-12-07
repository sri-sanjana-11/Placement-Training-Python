a=input("Enter password:")
l=len(a)
if(l>=8)and("0","1","3","4","5","6","7","8","9" in a)and("@","#","&" in a):
    print("valid")
else:
    print("invalid")
    
