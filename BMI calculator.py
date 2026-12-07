#BMI calculator
w= float(input("Enter the weight:"))
h= float(input("Enter the height:"))
BMI = w/(h**2)
if(BMI<18.5):
    print("Underweight:", BMI)
elif(BMI>=18.5 and BMI<=24.9):
    print("Normal", BMI)
elif(BMI>=25 and BMI<=29.9):
    print("Overweight:", BMI)
else:
    print("Obese:", BMI)

