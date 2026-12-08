# Name: Akash
# USN: 1BM24CS026
# Date: 29-09-2026

def vacuum(location, A, B):
    print('Initial state:', location, A, B)
    while A == 'Dirty' or B == 'Dirty':
        if location == 'A':
            if A == 'Dirty':
                print('Suck at A')
                A = 'Clean'
            else:
                print('Move Right')
                location = 'B'
        else:
            if B == 'Dirty':
                print('Suck at B')
                B = 'Clean'
            else:
                print('Move Left')
                location = 'A'
    print('Goal reached:', location, A, B)

states = [('A','Dirty','Dirty'), ('B','Dirty','Dirty'),
          ('A','Clean','Dirty'), ('B','Dirty','Clean'),
          ('A','Dirty','Clean'), ('B','Clean','Dirty'),
          ('A','Clean','Clean'), ('B','Clean','Clean')]
for i, state in enumerate(states, 1):
    print('State', i)
    vacuum(*state)
    print()
