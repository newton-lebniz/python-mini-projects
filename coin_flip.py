import random

def flip_a_coin():
    return random.choice(['heads','tails'])

def main():
    print("Coin flip simulator")
    while True:
        input("press enter to flip the coin")
        result = flip_a_coin()
        print(f"{result}")

if __name__ == "__main__":
    main()
