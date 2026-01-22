import random

def roll_dice(sides=6):
    return random.randint(1,6)

while True:
    print("Dice rolled:", roll_dice())
    choice = input("roll again? (yes/no):").lower()
    if choice != 'yes':
        break

