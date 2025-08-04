def print_board(board):
    print()
    for row in board:
        print(" | ".join(row))
        print("-" * 9)
    print()

def check_win(board, player):
    # Check rows, columns and diagonals
    for row in board:
        if all(cell == player for cell in row):
            return True

    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)) or \
       all(board[i][2 - i] == player for i in range(3)):
        return True

    return False

def check_draw(board):
    return all(cell in ["X", "O"] for row in board for cell in row)

def tic_tac_toe():
    board = [["1", "2", "3"],
             ["4", "5", "6"],
             ["7", "8", "9"]]

    current_player = "X"

    print("Welcome to Tic-Tac-Toe (2 Player Mode)!")
    print_board(board)

    while True:
        move = input(f"Player {current_player}, choose a cell (1–9): ")

        if move not in [str(n) for n in range(1, 10)]:
            print("Invalid input. Choose a number from 1 to 9.")
            continue

        # Find and update the board
        updated = False
        for i in range(3):
            for j in range(3):
                if board[i][j] == move:
                    board[i][j] = current_player
                    updated = True
                    break
            if updated:
                break

        if not updated:
            print("Cell already taken. Try again.")
            continue

        print_board(board)

        if check_win(board, current_player):
            print(f"🎉 Player {current_player} wins!")
            break

        if check_draw(board):
            print("It's a draw!")
            break

        # Switch player
        current_player = "O" if current_player == "X" else "X"

# Start the game
tic_tac_toe()
