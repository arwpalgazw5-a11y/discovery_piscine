import sys
import random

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

best_path = []
best_moves = 32
seen = {}


# Get starting board
def get_start():
    if len(sys.argv) > 1:
        numbers = []
        for word in sys.argv[1:]:
            numbers.append(int(word))
    else:
        numbers = random.sample(range(9), 9)

    if sorted(numbers) != list(range(9)):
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


# DFS
def dfs(board, path):
    global best_path
    global best_moves

    moves = len(path)

    # this path is not shorter
    if moves >= best_moves:
        return

    # we reached this board before with less moves
    if board in seen:
        if seen[board] <= moves:
            return

    seen[board] = moves

    # found a shorter path
    if board == GOAL:
        best_moves = moves
        best_path = path.copy()
        print("Solving in", moves, "moves")
        return

    for new_board in neighbors(board):
        path.append(new_board)
        dfs(new_board, path)
        path.pop()          # go back one step


# Main
start = get_start()

print("Initial state of the puzzle:")
print_board(start)
print("Solving the puzzle...")

if is_solvable(start):
    dfs(start, [])
    print("Shortest path found:", best_moves, "moves")

    for i in range(len(best_path)):
        print("Step " + str(i + 1) + ":")
        print_board(best_path[i])
else:
    print("Puzzle is unsolvable!")