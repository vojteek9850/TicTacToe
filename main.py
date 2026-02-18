print("""Welcome to Tic Tac Toe
==============================
GAME RULES
Each player can place one mark (or stone)
per turn on the 3x3 grid. The WINNER is
who succeeds in placing three of their
marks in a:
* horizontal,
* vertical or
* diagonal row
==============================
Lets play the game""")

def print_board(board):
    print("\n+---+---+---+")
    print(f"| {board[0]} | {board[1]} | {board[2]} |")
    print("+---+---+---+")
    print(f"| {board[3]} | {board[4]} | {board[5]} |")
    print("+---+---+---+")
    print(f"| {board[6]} | {board[7]} | {board[8]} |")
    print("+---+---+---+\n")


def check_winner(board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
        (0, 4, 8), (2, 4, 6)              # diagonals
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    return None


def is_draw(board):
    return " " not in board


def main():
    board = [" "] * 9
    current_player = "X"

    print("\nWelcome to Tic Tac Toe!")
    print("=" * 30)

    while True:
        print_board(board)

        move = input(f"Player {current_player} | Enter move (1-9): ")

        if not move.isdigit() or not 1 <= int(move) <= 9:
            print(" Invalid input. Choose 1–9.")
            continue

        pos = int(move) - 1

        if board[pos] != " ":
            print(" That spot is taken.")
            continue

        board[pos] = current_player

        winner = check_winner(board)
        if winner:
            print_board(board)
            print(f"Congratulations! Player {winner} WON!")
            break

        if is_draw(board):
            print_board(board)
            print("🤝 It's a draw!")
            break

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    main()

