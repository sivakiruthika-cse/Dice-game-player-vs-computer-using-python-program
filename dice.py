import random

print("Dice Game – Player vs Computer")

player = random.randint(1,6)
computer = random.randint(1,6)

print("Player rolled:", player)
print("Computer rolled:", computer)

if player > computer:
    print("Player Wins")
elif computer > player:
    print("Computer Wins")
else:
    print("Match Tie")
