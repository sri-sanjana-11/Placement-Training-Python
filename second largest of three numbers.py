#Second largest of Three Numbers
a=int(input("Enter a value:"))
b=int(input("Enter b value:"))
c=int(input("Enter c value:"))
if (a>b and a>c):
      if(b>c):
          print("Second Largest", b)
      else:
          print("Second Largest", c)
elif(b>a and b>c):
    if(a>c):
        print("Second Largest:", a)
    else:
        print("Second Largest:", c)
else:
    if(a>b):
        print("Second Largest:", a)
    else:
        print("Second Largest:", b)
      
