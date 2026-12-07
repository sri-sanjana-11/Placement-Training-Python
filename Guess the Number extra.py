#Guess the Number extra
s=143
while True:
    n = int(input("Enter a Guess (3 digit): "))
    if(n>s):
        print("Too High")
    elif(n<s):
        print("Too Low")
    elif(n==s):
        print("Correct Guess")
        break
    else:
        print("Invalid Guess")
