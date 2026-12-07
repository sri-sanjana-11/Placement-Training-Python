#Guess The Number
s=354
while True:
    n = int(input("Enter a Guess (3 digit): "))
    if(100<=n<=999):
        if(s+100>n>s):
            print("High but you are near")
        elif(n>s):
            print("Too High")
        elif(s-100<n<s):
            print("Low but you are near")
        elif(n<s):
            print("Too Low")
        elif(n==s):
            print("Correct Guess")
            break
        else:
            print("Invalid Guess")
    else:
        print("Guess eh 3 digit kula than da mental")
