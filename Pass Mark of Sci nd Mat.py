#check pass mark of both maths and science
a= int(input("Enter the Maths Marks"))
b= int(input("Enter the Science Marks"))
if(a>=35 and b>=35):
    print("Pass on both Subjects")
elif(a>=35):
    print("Pass on Maths only")
elif(b>=35):
    print("Pass on Science only")
else:
    print("Fail on both Subjects")
