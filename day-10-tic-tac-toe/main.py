def create_board():
    return [[" " for _ in range(3)] for _ in range(3)]

def print_board(board):
    print()
    for i, row in enumerate(board):
        print(" " + " | ".join(row) + " ")
        if i < 2:
            print("---+---+---")
    print()

def get_move(board, player):
    while True:
        try:
            spot = int(input(f"Player {player}, choose a spot (1-9): "))
        except ValueError:
            print("Please enter a number from 1 to 9.")
            continue

        if not 1 <= spot <= 9:
            print("Please enter a number from 1 to 9.")
            continue

        row, col = divmod(spot - 1, 3)
        if board[row][col] != " ":
            print("That spot is already taken.")
            continue

        return row, col

def check_winner(board):
    lines = []
    lines.extend(board)                                          # 3 rows
    for c in range(3):
        lines.append([board[r][c] for r in range(3)])            # 3 columns
    lines.append([board[i][i] for i in range(3)])                # diagonal
    lines.append([board[i][2 - i] for i in range(3)])            # other diagonal

    for line in lines:
        if line[0] != " " and line[0] == line[1] == line[2]:
            return line[0]
    return None

def is_full(board):
    return all(cell != " " for row in board for cell in row)

def play_game():
    board = create_board()
    player = "X"

    print("\nSpots are numbered like this:")
    print(" 1 | 2 | 3 \n---+---+---\n 4 | 5 | 6 \n---+---+---\n 7 | 8 | 9 ")

    while True:
        print_board(board)
        row, col = get_move(board, player)
        board[row][col] = player

        winner = check_winner(board)
        if winner:
            print_board(board)
            print(f"Player {winner} wins! 🎉")
            return

        if is_full(board):
            print_board(board)
            print("It's a draw.")
            return

        player = "O" if player == "X" else "X"

print("Welcome to Tic-Tac-Toe!")

while True:
    play_game()
    again = input("Play again? (y/n): ").lower().strip()
    if again != "y":
        print("Thanks for playing!")
        break