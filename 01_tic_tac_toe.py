# Name: Akash
# USN: 1BM24CS026
# Date: 29-09-2026

board = [' '] * 9
wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6),
        (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def show():
    for i in range(0, 9, 3):
        print(' | '.join(board[i:i+3]))
        if i < 6:
            print('---------')

def won(player):
    return any(all(board[i] == player for i in line)
               for line in wins)

def minimax(maximizing):
    if won('O'):
        return 1
    if won('X'):
        return -1
    if ' ' not in board:
        return 0
    scores = []
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O' if maximizing else 'X'
            scores.append(minimax(not maximizing))
            board[i] = ' '
    return max(scores) if maximizing else min(scores)

def computer_move():
    best, move = -2, None
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False)
            board[i] = ' '
            if score > best:
                best, move = score, i
    board[move] = 'O'
    print('Computer chose:', move + 1)

while True:
    try:
        pos = int(input('Enter position (1-9): ')) - 1
    except ValueError:
        print('Invalid input')
        continue
    if not 0 <= pos < 9 or board[pos] != ' ':
        print('Invalid move')
        continue
    board[pos] = 'X'
    if won('X') or ' ' not in board:
        show()
        print('Human wins' if won('X') else 'Draw')
        break
    computer_move()
    show()
    if won('O') or ' ' not in board:
        print('Computer wins' if won('O') else 'Draw')
        break
