import random

def roll_d20():
    roll = random.randint(1, 20)
    print(f"You rolled a {roll}")

if __name__ == "__main__":
    roll_d20()