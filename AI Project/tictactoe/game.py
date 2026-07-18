class TicTacToe:
    def __init__(self):
        self.board = [" " for _ in range(9)]

    def make_move(self, position, symbol):
        self.board[position] = symbol

    def undo_move(self, position):
        self.board[position] = " "

    def available_moves(self):
        return [i for i, cell in enumerate(self.board) if cell == " "]

    def is_board_full(self):
        return " " not in self.board

    def get_winner(self):
        winning_lines = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],
            [2, 4, 6],
        ]

        for line in winning_lines:
            a, b, c = line
            if self.board[a] == self.board[b] == self.board[c] and self.board[a] != " ":
                return self.board[a]

        return None

    def is_over(self):
        return self.get_winner() is not None or self.is_board_full()
