

import random
from typing import List, Tuple


def get_int(prompt: str, minimum: int = None, maximum: int = None) -> int:
    """Safely get an integer from the user within optional bounds."""
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
            if minimum is not None and number < minimum:
                print(f"Please enter a number greater than or equal to {minimum}.")
                continue
            if maximum is not None and number > maximum:
                print(f"Please enter a number less than or equal to {maximum}.")
                continue
            return number
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_bet(balance: int) -> int:
    """Prompt the user for a valid bet based on available balance."""
    return get_int(f"Enter your bet (1 - {balance}): ", minimum=1, maximum=balance)


def pause() -> None:
    input("\\nPress Enter to continue...")


# -------------------------
# Blackjack
# -------------------------

def draw_card() -> str:
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    return random.choice(ranks)


def hand_value(hand: List[str]) -> int:
    value = 0
    aces = 0

    for card in hand:
        if card in ['J', 'Q', 'K']:
            value += 10
        elif card == 'A':
            value += 11
            aces += 1
        else:
            value += int(card)

    while value > 21 and aces > 0:
        value -= 10
        aces -= 1

    return value


def display_hand(name: str, hand: List[str], hide_first: bool = False) -> None:
    if hide_first:
        shown = ", ".join(hand[1:])
        print(f"{name}: ['?', {shown}]")
    else:
        print(f"{name}: {hand} (value: {hand_value(hand)})")


def play_blackjack(balance: int) -> int:
    print("\\n=== BLACKJACK ===")
    print("Try to get closer to 21 than the dealer without going over.")

    bet = get_bet(balance)

    player_hand = [draw_card(), draw_card()]
    dealer_hand = [draw_card(), draw_card()]

    while True:
        print()
        display_hand("Dealer", dealer_hand, hide_first=True)
        display_hand("Player", player_hand)

        if hand_value(player_hand) == 21:
            print("Blackjack!")
            break

        choice = input("Would you like to (h)it or (s)tand? ").strip().lower()
        if choice == 'h':
            player_hand.append(draw_card())
            if hand_value(player_hand) > 21:
                print()
                display_hand("Player", player_hand)
                print("You busted. You lose.")
                return balance - bet
        elif choice == 's':
            break
        else:
            print("Invalid choice. Enter 'h' or 's'.")

    print()
    print("Dealer reveals hand:")
    display_hand("Dealer", dealer_hand)

    while hand_value(dealer_hand) < 17:
        dealer_hand.append(draw_card())
        print("Dealer hits...")
        display_hand("Dealer", dealer_hand)

    player_total = hand_value(player_hand)
    dealer_total = hand_value(dealer_hand)

    if dealer_total > 21:
        print("Dealer busted. You win!")
        return balance + bet
    if player_total > dealer_total:
        print("You win!")
        return balance + bet
    if player_total < dealer_total:
        print("Dealer wins.")
        return balance - bet

    print("Push. It's a tie.")
    return balance


# -------------------------
# Roulette
# -------------------------

def play_roulette(balance: int) -> int:
    print("\\n=== ROULETTE ===")
    print("Bet on a number (0-36), red/black, or even/odd.")
    bet = get_bet(balance)

    print("\\nBet types:")
    print("1. Exact number")
    print("2. Red or Black")
    print("3. Even or Odd")

    bet_type = get_int("Choose a bet type (1-3): ", minimum=1, maximum=3)
    winning_number = random.randint(0, 36)

    red_numbers = {
        1, 3, 5, 7, 9, 12, 14, 16, 18, 19,
        21, 23, 25, 27, 30, 32, 34, 36
    }
    if winning_number == 0:
        winning_color = "green"
    elif winning_number in red_numbers:
        winning_color = "red"
    else:
        winning_color = "black"

    if bet_type == 1:
        chosen_number = get_int("Choose a number (0-36): ", minimum=0, maximum=36)
        print(f"Roulette spins... Winning number: {winning_number} ({winning_color})")
        if chosen_number == winning_number:
            print("Exact match! You win 35x your bet!")
            return balance + (bet * 35)
        print("No match. You lose.")
        return balance - bet

    if bet_type == 2:
        chosen_color = input("Choose 'red' or 'black': ").strip().lower()
        while chosen_color not in {"red", "black"}:
            print("Invalid choice.")
            chosen_color = input("Choose 'red' or 'black': ").strip().lower()

        print(f"Roulette spins... Winning number: {winning_number} ({winning_color})")
        if chosen_color == winning_color:
            print("You win!")
            return balance + bet
        print("You lose.")
        return balance - bet

    chosen_parity = input("Choose 'even' or 'odd': ").strip().lower()
    while chosen_parity not in {"even", "odd"}:
        print("Invalid choice.")
        chosen_parity = input("Choose 'even' or 'odd': ").strip().lower()

    parity = "none" if winning_number == 0 else ("even" if winning_number % 2 == 0 else "odd")
    print(f"Roulette spins... Winning number: {winning_number} ({winning_color})")

    if chosen_parity == parity:
        print("You win!")
        return balance + bet

    print("You lose.")
    return balance - bet


# -------------------------
# Slots
# -------------------------

def spin_slots() -> Tuple[str, str, str]:
    symbols = ["Cherry", "Lemon", "Bell", "Star", "Seven"]
    return tuple(random.choice(symbols) for _ in range(3))


def play_slots(balance: int) -> int:
    print("\\n=== SLOTS ===")
    print("Match symbols to win!")

    bet = get_bet(balance)
    reels = spin_slots()
    print(f"Spinning... {reels[0]} | {reels[1]} | {reels[2]}")

    if reels[0] == reels[1] == reels[2]:
        if reels[0] == "Seven":
            print("Jackpot! Triple Sevens! You win 10x your bet!")
            return balance + (bet * 10)
        print("Three of a kind! You win 5x your bet!")
        return balance + (bet * 5)

    if reels[0] == reels[1] or reels[1] == reels[2] or reels[0] == reels[2]:
        print("Two matching symbols! You win 2x your bet!")
        return balance + (bet * 2)

    print("No match. You lose.")
    return balance - bet


# -------------------------
# Main App
# -------------------------

def show_menu(balance: int) -> None:
    print("\\n" + "=" * 35)
    print("        PYTHON CASINO")
    print("=" * 35)
    print(f"Current Balance: ${balance}")
    print("1. Blackjack")
    print("2. Roulette")
    print("3. Slots")
    print("4. Quit")


def main() -> None:
    print("Welcome to the Python Casino!")
    starting_balance = get_int("Enter your starting balance: ", minimum=1)
    balance = starting_balance

    while balance > 0:
        show_menu(balance)
        choice = get_int("Choose an option (1-4): ", minimum=1, maximum=4)

        if choice == 1:
            balance = play_blackjack(balance)
        elif choice == 2:
            balance = play_roulette(balance)
        elif choice == 3:
            balance = play_slots(balance)
        elif choice == 4:
            break

        print(f"Your new balance is: ${balance}")
        if balance <= 0:
            print("You're out of money. Game over!")
            break

        pause()

    print(f"\\nThanks for playing! You finished with ${balance}.")


if __name__ == "__main__":
    main()
