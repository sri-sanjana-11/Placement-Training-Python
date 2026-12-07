password= input("Enter the password:")
a= len(password)
if(a>=8) and ("0","1","2","3","4","5","6","7","8","9" in password) and ("@","#","$" in password):
    print("Valid")
else:
    print("Invalid")
