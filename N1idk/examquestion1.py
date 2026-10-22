c = 0
while c <= 8:
    height = float(input("Enter your height in centimeters: "))
    if height < 140 and height >= 120: 
        ans = input("Are you riding with a adult? ")
        if ans == "yes":
            print("You can ride but with a adult.")
        else:
            print("You can't ride.")
        c = c + 1
    elif height >= 140:
        print("You can ride")
        c = c + 1
else:
    print("You can't ride")
    c = c + 1