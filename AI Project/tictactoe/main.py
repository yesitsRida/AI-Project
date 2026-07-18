from game import TicTacToe
from ai import get_best_move
from display import (
    print_board,
    print_welcome,
    print_result,
    get_player_move,
    ask_play_again,
    choose_difficulty,
    choose_symbol
)


def run_game():
    print_welcome()

    while True:
        game = TicTacToe()
        player_symbol, ai_symbol = choose_symbol()
        depth_limit = choose_difficulty()

        current_turn = "X"

        while not game.is_over():
            print_board(game.board)

            if current_turn == player_symbol:
                move = get_player_move(game)
                game.make_move(move, player_symbol)
            else:
                print("\n  AI is thinking...\n")
                move = get_best_move(game, ai_symbol, player_symbol, depth_limit)
                game.make_move(move, ai_symbol)
                print(f"  AI played at position {move + 1}")

            current_turn = ai_symbol if current_turn == player_symbol else player_symbol

        print_board(game.board)
        winner = game.get_winner()
        print_result(winner, player_symbol, ai_symbol)

        if not ask_play_again():
            print("\n  Thanks for playing. Goodbye!\n")
            break


if __name__ == "__main__":
    run_game()
