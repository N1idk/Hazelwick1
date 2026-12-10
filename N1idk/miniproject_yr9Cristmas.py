password = input("Enter a password: ")
capitals = 0
numbers = 0
symbols = 0

if len(password) < 8:
    print("Weak")
else:
    print("Ok")

for char in password:
    if char.isupper():
        capitals = capitals + 1
    elif char.isdigit():
        numbers = numbers + 1
    elif not char.isalnum():
        symbols = symbols + 1

if len(password) < 8:
    strength = "Weak"
    print("Add a minimum of 1 capital,a number and make it has 8 charecters to have a medium level password.")
elif capitals == 1 or numbers == 1:
    strength = "Medium"
    print("Add a symbol to make your password strong level.")
elif symbols == 1:
    strength = "Strong"