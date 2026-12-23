def solve_n_queens(n):
    result = []
    board = [["."] * n for _ in range(n)]

    cols = set()
    diag1 = set()
    diag2 = set()

    def backtrack(row):
        if row == n:
            solution = ["".join(r) for r in board]
            result.append(solution)
            return

        for col in range(n):

            if (
                col in cols
                or row - col in diag1
                or row + col in diag2
            ):
                continue

            # Make choice
            board[row][col] = "Q"
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)

            # Explore
            backtrack(row + 1)

            # Undo choice
            board[row][col] = "."
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)

    return result

solutions = solve_n_queens(4)

for solution in solutions:
    for row in solution:
        print(" | ".join(row))
    print()