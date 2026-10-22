hours = -1
total = 0
while hours != 0
    hours = int(input("Enter how many hours your parking here? "))
    choice = input("Is your car electric? ")
if choice == "electric":
    total = hours * 2
    print(f"Your total is £{total}.")


