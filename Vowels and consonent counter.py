n=input("Enter a sentence:")
v=0
c=0
vowel='a','e','i','o','u'
for char in n.lower():
    if char in vowel:
        v=v+1
    elif char.isalpha():
        c=c+1
print(v)
print(c)

