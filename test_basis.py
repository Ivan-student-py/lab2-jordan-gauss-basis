from itertools import combinations
from src.jordan_gauss_fixed_basis import jordan_gauss_with_fixed_basis
from src.io_utils import read_matrix_from_file
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))


def vector_to_str(vec):
    """Преобразует вектор Fraction в строку для печати."""
    return "[" + ", ".join(str(x) for x in vec) + "]"


if __name__ == "__main__":
    matrix = read_matrix_from_file("data/test_mini.txt")
    n = len(matrix[0]) - 1
    r = 2

    print("Тестовая система:")
    for row in matrix:
        print([str(x) for x in row])
    print(f"\nЧисло переменных: {n}, предполагаемый ранг: {r}")
    print("=" * 50)

    all_solutions = []

    # Перебор всех комбинации из n=3 по r=2
    for basis_cols in combinations(range(n), r):
        print(
            f"\nПопытка базиса: {[f'x{i+1}' for i in basis_cols]} (столбцы {list(basis_cols)})")

        solution = jordan_gauss_with_fixed_basis(matrix, list(basis_cols))

        if solution is not None:
            print(f"Найдено решение: {vector_to_str(solution)}")
            all_solutions.append((basis_cols, solution))
        else:
            print("Комбинация недопустима")

    print("\n" + "=" * 50)
    print("Все найденные базисные решения:")
    for basis, sol in all_solutions:
        print(f"Базис {basis} -> {vector_to_str(sol)}")
