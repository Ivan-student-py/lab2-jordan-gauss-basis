from typing import List, Tuple
from itertools import combinations
from .fraction import Fraction
from .jordan_gauss_fixed_basis import jordan_gauss_with_fixed_basis

Matrix = List[List[Fraction]]
Vector = List[Fraction]


def compute_rank(matrix: Matrix) -> int:
    A = [row[:] for row in matrix]
    m = len(A)
    n = len(A[0]) - 1
    rank = 0

    for col in range(n):
        if rank >= m:
            break

        pivot_row = -1
        for i in range(rank, m):
            if A[i][col] != Fraction(0):
                pivot_row = i
                break

        if pivot_row == -1:
            continue

        A[rank], A[pivot_row] = A[pivot_row], A[rank]

        for i in range(rank + 1, m):
            if A[i][col] != Fraction(0):
                factor = A[i][col] / A[rank][col]
                for j in range(col, n + 1):
                    A[i][j] = A[i][j] - factor * A[rank][j]

        rank += 1

    return rank


def find_all_basis_solutions(matrix: Matrix) -> List[Tuple[Tuple[int, ...], Vector, Matrix]]:
    """
    Нахождение всех базисных решений системы.
    """
    n = len(matrix[0]) - 1

    r = compute_rank(matrix)
    print(f"Определён ранг системы: r = {r} (переменных: n = {n})")

    if r == 0:
        if all(row[-1] == Fraction(0) for row in matrix):
            # Бесконечно много решений, но базисных — нет (все свободные)
            return []
        else:
            # Противоречие — нет решений
            return []

    if r > n:
        r = n

    all_solutions = []

    total_combinations = 0
    valid_combinations = 0

    for basis_cols in combinations(range(n), r):
        total_combinations += 1
        result = jordan_gauss_with_fixed_basis(matrix, list(basis_cols))
        if result is not None:
            solution, final_matrix = result
            valid_combinations += 1
            all_solutions.append((basis_cols, solution, final_matrix))

    print(f"Проверено комбинаций: {total_combinations}")
    print(f"Допустимых базисов: {valid_combinations}")

    return all_solutions
