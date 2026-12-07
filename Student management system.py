RegNO= input("Enter register number:")
Name= input("Enter the Name:")
Dept= input("Enter Department:")
Clg= input("Enter College:")
Email= input("Enter Email:")
Mob= int(input("Enter the mob.no:"))

s1=int(input("Tamil Mark:"))
s2=int(input("English Mark:"))
s3=int(input("Maths Mark:"))
s4=int(input("Science Mark:"))
s5=int(input("Social Mark:"))
Total= s1+s2+s3+s4+s5
print("Total:", Total)
Avg= Total/5
print("Average:", Avg)

if (Avg>=90 and Avg<=100):
    print("Grade A Bio Maths")
elif (Avg>=80 and Avg<=89):
    print("Grade B CS/Maths")
elif (Avg>=70 and Avg<=79):
    print("Grade C CS/Com")
elif(Avg>=60 and Avg<=69):
    print("Grade D CA/History")
else:
    print("Not Eligible")
