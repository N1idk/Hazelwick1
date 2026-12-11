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

if len(password) < 8 or capitals == 0 or numbers == 0:
    strength = "Weak"
    print(f"{strength}, Add a minimum of 1 capital, a number and make it has 8 characters to have a medium level password.")
elif capitals >= 1 and numbers >= 1:
    strength = "Medium"
    print(f"{strength}, Add a symbol to make your password strong level.")
elif symbols >= 1:
    strength = "Strong"
    print(f"Congrats your password's strength is now {strength}!")

#end