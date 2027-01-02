import sys                          # تغيير
import random
from collections import deque

MOVES = {
    0: [3, 1],
    1: [4, 0, 2],
    2: [5, 1],
    3: [0, 6, 4],
    4: [1, 7, 3, 5],
    5: [2, 8, 4],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7]
}

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


# Get starting board
def get_start():
    if len(sys.argv) > 1:                       # تغيير: أرقام المقيّم
        numbers = []
        for word in sys.argv[1:]:
            numbers.append(int(word))
    else:
        numbers = random.sample(range(9), 9)

    if sorted(numbers) != list(range(9)):       # تغيير: رفض الإدخال الغلط
        print("Please enter the numbers 0 to 8, once each.")
        sys.exit(1)

    return tuple(numbers)


# Print board
def print_board(board):
    print(board[0], board[1], board[2])
    print(board[3], board[4], board[5])
    print(board[6], board[7], board[8])


# Get possible moves
def neighbors(board):
    result = []
    zero = board.index(0)

    for position in MOVES[zero]:
        new_board = list(board)

        temp = new_board[zero]
        new_board[zero] = new_board[position]
        new_board[position] = temp

        result.append(tuple(new_board))

    return result


# Check puzzle
def is_solvable(board):
    numbers = []

    for number in board:
        if number != 0:
            numbers.append(number)

    count = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                count = count + 1

    if count % 2 == 0:
        return True
    else:
        return False


# BFS
def bfs(start):
    queue = deque()
    queue.append(start)

    parent = {}                      # تغيير: شلنا visited لأنه بطيء
    parent[start] = None

    while len(queue) > 0:
        board = queue.popleft()

        if board == GOAL:
            path = []

            while board != start:
                path.append(board)
                board = parent[board]

            path.reverse()
            return path

        next_boards = neighbors(board)

        for new_board in next_boards:
            if new_board not in parent:      # تغيير
                parent[new_board] = board
                queue.append(new_board)


# Main
start = get_start()

print("Initial state of the puzzle:")               # تغيير
print_board(start)
print("Solving the puzzle...")                      # تغيير

if is_solvable(start):
    path = bfs(start)
    print("Solution found in", len(path), "steps.")  # تغيير

    for i in range(len(path)):
        print("Step " + str(i + 1) + ":")            # تغيير
        print_board(path[i])
else:
    print("Puzzle is unsolvable!")