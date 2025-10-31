def play(board):
    # Determine current player
    x_count = board.count('x')
    o_count = board.count('o')
    current = 'x' if x_count == o_count else 'o'
    opponent = 'o' if current == 'x' else 'x'
    
    # Winning combinations
    wins = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    
    def available_moves():
        return [i for i, v in enumerate(board) if v == '']
    
    def is_winning_move(player, move):
        temp = board.copy()
        temp[move] = player
        for combo in wins:
            if all(temp[i] == player for i in combo):
                return True
        return False
    
    # 1. Win if possible
    for move in available_moves():
        if is_winning_move(current, move):
            return move
    
    # 2. Block opponent's win
    for move in available_moves():
        if is_winning_move(opponent, move):
            return move
    
    # 3. Create a fork
    for move in available_moves():
        temp = board.copy()
        temp[move] = current
        win_count = sum(is_winning_move(current, m) for m in available_moves())
        if win_count >= 2:
            return move
    
    # 4. Block opponent's fork
    for move in available_moves():
        temp = board.copy()
        temp[move] = opponent
        win_count = sum(is_winning_move(opponent, m) for m in available_moves())
        if win_count >= 2:
            return move
    
    # 5. Take center
    if board[4] == '':
        return 4
    
    # 6. Opposite corner
    opposite = {0: 8, 8: 0, 2: 6, 6: 2}
    for i, j in opposite.items():
        if board[i] == opponent and board[j] == '':
            return j
    
    # 7. Empty corner
    for i in [0, 2, 6, 8]:
        if board[i] == '':
            return i
    
    # 8. Empty side
    for i in [1, 3, 5, 7]:
        if board[i] == '':
            return i
    
    # Board full (shouldn’t happen)
    return -1
