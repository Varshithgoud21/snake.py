import random

snakes = {16: 6, 47: 26, 49: 11, 56: 53, 62: 19, 64: 60, 87: 24, 93: 73, 95: 75, 98: 78}
ladders = {1: 38, 4: 14, 9: 31, 21: 42, 28: 84, 36: 44, 51: 67, 71: 91, 80: 100}

def roll_dice():
    return random.randint(1, 6)

def play_turn(player, position):
    input(f"\n{player}, press Enter to roll the dice...")
    dice = roll_dice()
    print(f"{player} rolled a {dice}")
    position += dice
    if position > 100:
        position = 100 - (position - 100)
    if position in snakes:
        print(f"Oh no! {player} got bitten by a snake! Slide down to {snakes[position]}")
        position = snakes[position]
    elif position in ladders:
        print(f"Yay! {player} climbed a ladder to {ladders[position]}")
        position = ladders[position]
    print(f"{player} is now on square {position}")
    return position

def main():
    print("🎲 Welcome to Snake and Ladders 🎲")
    p1_pos = p2_pos = 0
    while True:
        p1_pos = play_turn("Player 1", p1_pos)
        if p1_pos == 100:
            print("🏆 Player 1 wins!")
            break
        p2_pos = play_turn("Player 2", p2_pos)
        if p2_pos == 100:
            print("🏆 Player 2 wins!")
            break

if __name__ == "__main__":
    main()
