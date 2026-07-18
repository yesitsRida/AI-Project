def minimax(game, depth, is_maximizing, ai_symbol, player_symbol, depth_limit):
    winner = game.get_winner()

    if winner == ai_symbol:
        return 10 - depth
    if winner == player_symbol:
        return depth - 10
    if game.is_board_full():
        return 0
    if depth == depth_limit:
        return 0

    moves = game.available_moves()

    if is_maximizing:
        best_score = -1000

        for move in moves:
            game.make_move(move, ai_symbol)
            score = minimax(game, depth + 1, False, ai_symbol, player_symbol, depth_limit)
            game.undo_move(move)
            if score > best_score:
                best_score = score

        return best_score

    else:
        best_score = 1000

        for move in moves:
            game.make_move(move, player_symbol)
            score = minimax(game, depth + 1, True, ai_symbol, player_symbol, depth_limit)
            game.undo_move(move)
            if score < best_score:
                best_score = score

        return best_score


def get_best_move(game, ai_symbol, player_symbol, depth_limit):
    best_score = -1000
    best_move = None

    for move in game.available_moves():
        game.make_move(move, ai_symbol)
        score = minimax(game, 0, False, ai_symbol, player_symbol, depth_limit)
        game.undo_move(move)

        if score > best_score:
            best_score = score
            best_move = move

    return best_move
