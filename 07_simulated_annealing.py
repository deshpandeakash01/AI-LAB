# Name: Akash
# USN: 1BM24CS026
# Date: 3-11-2026

import random
import math

N = 8

def conflicts(board):
    count = 0
    for i in range(N):
        for j in range(i+1, N):
            if (board[i] == board[j] or
                abs(board[i]-board[j]) == j-i):
                count += 1
    return count

def simulated_annealing():
    for attempt in range(100):
        board = random.sample(range(N), N)
        T = 100
        while T > 0.001:
            current_cost = conflicts(board)
            if current_cost == 0:
                return board
            neighbor = board.copy()
            i, j = random.sample(range(N), 2)
            neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
            delta = current_cost - conflicts(neighbor)
            if delta >= 0 or random.random() < math.exp(delta/T):
                board = neighbor
            T *= 0.99
        if conflicts(board) == 0:
            return board
    return None

random.seed(7)
solution = simulated_annealing()
if solution is not None:
    print('Solution:', solution)
    print('Number of conflicts:', conflicts(solution))
    print('Chess Board:')
    for r in range(N):
        print(' '.join('Q' if solution[r] == c else '.'
                       for c in range(N)))
else:
    print('No solution found')
