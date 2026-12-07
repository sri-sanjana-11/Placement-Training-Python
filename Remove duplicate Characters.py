#Remove Duplicate Characters
n=input("Enter a string:")
m=""
for char in n.lower():
    if char not in m:
        m=m+char
print(m)
        
        
