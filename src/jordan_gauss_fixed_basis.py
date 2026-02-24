from typing import List, Tuple, Optional
from .fraction import Fraction

Matrix = List[List[Fraction]]
Vector = List[Fraction]


def jordan_gauss_with_fixed_basis(
        matrix: Matrix, basis_cols: List[int]) -> Optional[Tuple[Vector, Matrix]]:
    """
    Применяет метод Жордана–Гаусса с фиксированным набором базисных столбцов.
    """
    A = [row[:] for row in matrix]
    m = len(A)
    n = len(A[0]) - 1
    r = len(basis_cols)

    if r > m or r > n:
        return None

    if any(col < 0 or col >= n for col in basis_cols):
        return None

    # print(f"\n[DEBUG] Начало обработки базиса: {[f'x{i+1}' for i in basis_cols]}")
    # print("[DEBUG] Исходная матрица:")
    # for row in A:
    #     print("[" + " ".join(str(x).rjust(8) for x in row) + "]")

    for k in range(r):
        col = basis_cols[k]

        pivot_row = -1
        max_val = Fraction(0)
        for i in range(k, m):
            val_abs = abs(A[i][col])
            if val_abs > max_val:
                max_val = val_abs
                pivot_row = i

        if pivot_row == -1 or max_val == Fraction(0):
            return None

        if pivot_row != k:
            A[k], A[pivot_row] = A[pivot_row], A[k]

        pivot_elem = A[k][col]
        for j in range(n + 1):
            A[k][j] = A[k][j] / pivot_elem

        # Обнуляем весь столбец col во всех остальных строках (правило прямоугольника)
        for i in range(m):
            if i == k:
                continue
            factor = A[i][col]
            if factor == Fraction(0):
                continue
            for j in range(n + 1):
                A[i][j] = A[i][j] - factor * A[k][j]

        # print(f"\n[DEBUG] После шага {k} (обработан столбец x{col+1}):")
        # for row in A:
        #     print("[" + " ".join(str(x).rjust(8) for x in row) + "]")

    # === Формирование решения ===
    # Инициализируем решение: все переменные = None (пока неизвестны)
    solution = [Fraction(0) for _ in range(n)]

    for i in range(r):
        found_col = None
        for j in basis_cols:
            if A[i][j] == Fraction(1):
                is_unit_col = True
                for ii in range(m):
                    if ii != i and A[ii][j] != Fraction(0):
                        is_unit_col = False
                        break
                if is_unit_col:
                    found_col = j
                    break

        if found_col is not None:
            # свободный член = значение переменной
            solution[found_col] = A[i][-1]
        else:
            return None

    final_matrix_trimmed = A[:r]
    return solution, final_matrix_trimmed
