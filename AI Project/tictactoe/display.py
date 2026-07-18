def clear_lines(n):
    for _ in range(n):
        print("\033[F\033[K", end="")


def print_welcome():
    print("\n" + "=" * 40)
    print("        TIC TAC TOE  |  MINIMAX AI")
    print("=" * 40)
    print("  Can you beat an algorithm?")
    print("=" * 40 + "\n")


def print_board(board):
    labels = [str(i + 1) if board[i] == " " else board[i] for i in range(9)]

    print()
    print(f"   {labels[0]} | {labels[1]} | {labels[2]}   ")
    print("  ---+---+---  ")
    print(f"   {labels[3]} | {labels[4]} | {labels[5]}   ")
    print("  ---+---+---  ")
    print(f"   {labels[6]} | {labels[7]} | {labels[8]}   ")
    print()


def print_result(winner, player_symbol, ai_symbol):
    print("\n" + "=" * 40)
    if winner == player_symbol:
        print("  YOU WIN! That was impressive.")
    elif winner == ai_symbol:
        print("  AI WINS. Better luck next time.")
    else:
        print("  It's a draw. Good effort!")
    print("=" * 40 + "\n")


def get_player_move(game):
    available = [str(m + 1) for m in game.available_moves()]

    while True:
        try:
            raw = input(f"  Your move (available: {', '.join(available)}): ").strip()
            position = int(raw) - 1

            if position in game.available_moves():
                return position
            else:
                print("  That spot is taken or out of range. Try again.")
        except ValueError:
            print("  Please enter a number between 1 and 9.")


def ask_play_again():
    while True:
        answer = input("  Play again? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Type y or n please.")


def choose_difficulty():
    print("  Select difficulty:")
    print("  1. Easy   (AI looks 2 moves ahead)")
    print("  2. Medium (AI looks 4 moves ahead)")
    print("  3. Hard   (AI plays perfectly)\n")

    mapping = {"1": 2, "2": 4, "3": 9}

    while True:
        choice = input("  Enter 1, 2, or 3: ").strip()
        if choice in mapping:
            return mapping[choice]
        print("  Please enter 1, 2, or 3.")


def choose_symbol():
    print("\n  Pick your symbol:")
    print("  1. X (goes first)")
    print("  2. O (goes second)\n")

    while True:
        choice = input("  Enter 1 or 2: ").strip()
        if choice == "1":
            print()
            return "X", "O"
        if choice == "2":
            print()
            return "O", "X"
        print("  Please enter 1 or 2.")
