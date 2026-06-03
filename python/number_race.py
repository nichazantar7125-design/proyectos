import random

print("NUMBER RACE")

players = int(input("Players (2-4): "))

while players < 2 or players > 4:

    print("Invalid option")
    players = int(input("Players (2-4): "))

print("1. Basic")
print("2. Intermediate")
print("3. Advanced")
print("4. Expert")

level = int(input("Level: "))

while level < 1 or level > 4:

    print("Invalid option")
    level = int(input("Level: "))

if level == 1:
    goal = 20

elif level == 2:
    goal = 30

elif level == 3:
    goal = 50

else:
    goal = 100

pos1 = 0
pos2 = 0
pos3 = 0
pos4 = 0

same1 = 0
same2 = 0
same3 = 0
same4 = 0

winner = 0

while winner == 0:

    dice1 = random.randint(1,6)
    dice2 = random.randint(1,6)

    print("\nPLAYER 1")
    print("Dice 1:", dice1)
    print("Dice 2:", dice2)

    pos1 = pos1 + dice1 + dice2

    if pos1 == pos2:
        pos2 = 0
        print("Player 2 returns to start")

    if pos1 == pos3:
        pos3 = 0
        print("Player 3 returns to start")

    if pos1 == pos4:
        pos4 = 0
        print("Player 4 returns to start")

    print("Position:", pos1)

    if dice1 == dice2:
        same1 = same1 + 1
    else:
        same1 = 0

    if same1 == 3:
        winner = 1

    if pos1 >= goal:
        winner = 1

    if winner == 0:

        dice1 = random.randint(1,6)
        dice2 = random.randint(1,6)

        print("\nPLAYER 2")
        print("Dice 1:", dice1)
        print("Dice 2:", dice2)

        pos2 = pos2 + dice1 + dice2

        if pos2 == pos1:
            pos1 = 0
            print("Player 1 returns to start")

        if pos2 == pos3:
            pos3 = 0
            print("Player 3 returns to start")

        if pos2 == pos4:
            pos4 = 0
            print("Player 4 returns to start")

        print("Position:", pos2)

        if dice1 == dice2:
            same2 = same2 + 1
        else:
            same2 = 0

        if same2 == 3:
            winner = 2

        if pos2 >= goal:
            winner = 2

    if players >= 3 and winner == 0:

        dice1 = random.randint(1,6)
        dice2 = random.randint(1,6)

        print("\nPLAYER 3")
        print("Dice 1:", dice1)
        print("Dice 2:", dice2)

        pos3 = pos3 + dice1 + dice2

        if pos3 == pos1:
            pos1 = 0
            print("Player 1 returns to start")

        if pos3 == pos2:
            pos2 = 0
            print("Player 2 returns to start")

        if pos3 == pos4:
            pos4 = 0
            print("Player 4 returns to start")

        print("Position:", pos3)

        if dice1 == dice2:
            same3 = same3 + 1
        else:
            same3 = 0

        if same3 == 3:
            winner = 3

        if pos3 >= goal:
            winner = 3

    if players == 4 and winner == 0:

        dice1 = random.randint(1,6)
        dice2 = random.randint(1,6)

        print("\nPLAYER 4")
        print("Dice 1:", dice1)
        print("Dice 2:", dice2)

        pos4 = pos4 + dice1 + dice2

        if pos4 == pos1:
            pos1 = 0
            print("Player 1 returns to start")

        if pos4 == pos2:
            pos2 = 0
            print("Player 2 returns to start")

        if pos4 == pos3:
            pos3 = 0
            print("Player 3 returns to start")

        print("Position:", pos4)

        if dice1 == dice2:
            same4 = same4 + 1
        else:
            same4 = 0

        if same4 == 3:
            winner = 4

        if pos4 >= goal:
            winner = 4

    print("\nPOSITIONS")
    print("Player 1:", pos1)
    print("Player 2:", pos2)

    if players >= 3:
        print("Player 3:", pos3)

    if players == 4:
        print("Player 4:", pos4)

print("\nWINNER PLAYER", winner)

