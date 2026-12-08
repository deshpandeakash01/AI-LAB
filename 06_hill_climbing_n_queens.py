# Name: Akash
# USN: 1BM24CS026
# Date: 27-10-2026

import random

def cost(board):
    return sum(abs(board[i]-board[j]) == j-i
               for i in range(len(board))
               for j in range(i+1, len(board)))

def hill_climb(board):
    while True:
        current = cost(board)
        if current == 0:
            return board
        best, best_cost = board, current
        for i in range(len(board)):
            for j in range(i+1, len(board)):
                neighbor = board.copy()
                neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
                c = cost(neighbor)
                if c < best_cost:
                    best, best_cost = neighbor, c
        if best_cost >= current:
            return board
        board = best

N = int(input('Enter number of queens: '))
random.seed(7)
board = random.sample(range(N), N)
print('Initial board:', board, 'Cost:', cost(board))
result = hill_climb(board)
print('Final board:', result)
print('Conflicts:', cost(result))
print('Goal reached' if cost(result) == 0 else 'Local minimum')
for r in range(N):
    print(' '.join('Q' if result[c] == r else '.' for c in range(N)))
