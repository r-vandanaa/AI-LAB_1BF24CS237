"""Tic-Tac-Toe with Minimax + Alpha-Beta Pruning (MAX = 'X', MIN = 'O')."""
import math

WIN_LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
nodes = 0

def winner(b):
    for a, c, d in WIN_LINES:
        if b[a] != ' ' and b[a] == b[c] == b[d]:
            return b[a]
    return None

def terminal_score(b, depth):
    w = winner(b)
    if w == 'X': return 10 - depth      # faster win is better
    if w == 'O': return depth - 10      # slower loss is better
    if ' ' not in b: return 0           # draw
    return None

def minimax(b, depth, is_max):
    """Plain minimax (no pruning) - for comparison."""
    global nodes
    nodes += 1
    s = terminal_score(b, depth)
    if s is not None: return s
    best = -math.inf if is_max else math.inf
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'X' if is_max else 'O'
            v = minimax(b, depth + 1, not is_max)
            b[i] = ' '
            best = max(best, v) if is_max else min(best, v)
    return best

def alphabeta(b, depth, alpha, beta, is_max):
    global nodes
    nodes += 1
    s = terminal_score(b, depth)
    if s is not None: return s
    if is_max:
        value = -math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X'
                value = max(value, alphabeta(b, depth + 1, alpha, beta, False))
                b[i] = ' '
                alpha = max(alpha, value)
                if alpha >= beta:       # beta cut-off
                    break
        return value
    else:
        value = math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'
                value = min(value, alphabeta(b, depth + 1, alpha, beta, True))
                b[i] = ' '
                beta = min(beta, value)
                if alpha >= beta:       # alpha cut-off
                    break
        return value

def best_move(b, player):
    is_max = (player == 'X')
    best_val = -math.inf if is_max else math.inf
    move = None
    for i in range(9):
        if b[i] == ' ':
            b[i] = player
            v = alphabeta(b, 1, -math.inf, math.inf, not is_max)
            b[i] = ' '
            if (is_max and v > best_val) or (not is_max and v < best_val):
                best_val, move = v, i
    return move

def show(b):
    for r in range(3):
        print(' ' + ' | '.join(b[3*r:3*r+3]))
        if r < 2: print('---+---+---')
    print()

if __name__ == "__main__":
    # 1) Pruning efficiency from empty board
    nodes = 0; v1 = minimax([' ']*9, 0, True);  n1 = nodes
    nodes = 0; v2 = alphabeta([' ']*9, 0, -math.inf, math.inf, True); n2 = nodes
    print("=== Node count from empty board ===")
    print(f"Minimax    : value={v1}, nodes={n1}")
    print(f"Alpha-Beta : value={v2}, nodes={n2}")
    print(f"Nodes saved: {n1-n2} ({100*(n1-n2)/n1:.1f}%)\n")

    # 2) AI vs AI full game
    print("=== AI (X) vs AI (O) ===")
    board, player = [' ']*9, 'X'
    show(board)
    while winner(board) is None and ' ' in board:
        m = best_move(board, player)
        board[m] = player
        print(f"{player} plays position {m}")
        show(board)
        player = 'O' if player == 'X' else 'X'
    print("Result:", winner(board) or "Draw")
