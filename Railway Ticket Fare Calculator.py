a= int(input("Enter the Age:"))
c= input("Enter the class:")
sleeper= 200
AC= 500
FirstClass= 1000
if(a<5):
    print("Free")
elif(a>=5 and a<=12):
    if(c=='sleeper'):
        fare= 200*(50/100)
        Total=sleeper-fare
        print("fare", Total)
    elif(c=='AC'):
        fare=500*(50/100)
        Total= AC-fare
        print("fare", Total)
    else:
        print("fare", 1000-(1000*(50/100)))

elif(a>=13 and a<=59):
    if(c=='sleeper'):
        print("fare", sleeper)
    elif(c=='AC'):
        print("fare", AC)
    else:
        print("fare", FirstClass)
elif(a>=60):
    if(c=='sleeper'):
        fare= 200*(30/100)
        Total=sleeper-fare
        print("fare", Total)
    elif(c=='AC   '):
        fare=500*(30/100)
        Total=AC-fare
        print("fare", Total)
    else:
        print("fare", 1000-(1000*(30/100)))
else:
    print("Insufficient Data")

        
