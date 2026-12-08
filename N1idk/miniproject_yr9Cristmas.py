password = input("Enter a password: ")
capitals = 0
numbers = 0
symbols = 0

if len(password) < 8:
    print("Weak password")
else:
    print("OK")