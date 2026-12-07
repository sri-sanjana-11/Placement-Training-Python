n=input("Enter a string:")
for char in n:
    if n.count(char)==1:
        print(char)
        break
    else:
        print("Non repeatitive character")
        break
        
        
        
