
import random

# Define the symbols and their values
symbols = ['🍒', '🍋', '🍊', '🔔', '💎']
payouts = {
    ('🍒', '🍒', '🍒'): 10,
    ('🍋', '🍋', '🍋'): 8,
    ('🍊', '🍊', '🍊'): 6,
    ('🔔', '🔔', '🔔'): 15,
    ('💎', '💎', '💎'): 20,
    # Add more payout rules here for different combinations
}

def spin_reels():
    # Simulate spinning three reels
    reel1 = random.choice(symbols)
    reel2 = random.choice(symbols)
    reel3 = random.choice(symbols)
    return [reel1, reel2, reel3]

def calculate_payout(result):
    # Check for winning combinations
    if tuple(result) in payouts:
        return payouts[tuple(result)]
    else:
        return 0

def play_slot_machine():
    print("Welcome to the Python Slot Machine!")
    input("Press Enter to spin the reels...")

    result = spin_reels()
    print(f"Reels: {result[0]} | {result[1]} | {result[2]}")

    payout = calculate_payout(result)
    if payout > 0:
        print(f"Congratulations! You won {payout} coins!")
    else:
        print("Sorry, no win this time.")

    print("Thanks for playing!")

if __name__ == "__main__":
    play_slot_machine()


