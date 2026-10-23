A =  0
B = 0
C = 0

while vote != "END":
    vote = input("Enter your vote: ")
    if vote == "A":
        A = A + 1
    elif vote == "B":
        B = B + 1
    elif vote == "C":
        C = C + 1

total = A + B + C
print(f"Candidate A received {A} votes")
print(f"Candidate A received {B} votes")
print(f"Candidate A received {C} votes")
print(f"The number of votes overall is {total}")
