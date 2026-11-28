"""Shared helpers for the CSAI4014 laboratory notebooks (Krishna Mittal, SAP 500124263)."""


def conflicts(board):
    """Count attacking pairs of queens.

    board[c] is the row of the queen in column c. Two queens attack each other if
    they share a row, or share a diagonal, i.e. abs(ri - rj) == abs(i - j).
    (Column conflicts are impossible: one queen per column by construction.)
    """
    n = len(board)
    bad = 0
    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                bad += 1
    return bad
