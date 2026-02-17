from src.basis_finder import find_all_basis_solutions
from src.io_utils import read_matrix_from_file
from src.fraction import Fraction
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))


def vector_to_str(vec):
    return "[" + ", ".join(str(x) for x in vec) + "]"


def print_matrix(matrix, title=""):
    if title:
        print(title)
    for row in matrix:
        formatted_row = [str(elem).rjust(8) for elem in row]
        print("[" + " ".join(formatted_row) + "]")


def main():
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        filepath = "data/system8.txt"

    print(f"Поиск всех базисных решений системы линейных уравнений")
    print(f"Файл с системой: {filepath}")
    print("=" * 60)

    try:
        matrix = read_matrix_from_file(filepath)
        m = len(matrix)
        n = len(matrix[0]) - 1
        print(f"Система: {m} уравнений, {n} переменных")

        print("\nИсходная расширенная матрица:")
        print_matrix(matrix)

        all_solutions = find_all_basis_solutions(matrix)

        print("\n" + "=" * 60)
        if not all_solutions:
            print("Не найдено допустимых базисных решений.")
            print("Возможные причины:")
            print("- Система несовместна (противоречива)")
            print("- Ранг системы = 0")
        else:
            print(f"Найдено {len(all_solutions)} базисных решений:\n")
            for i, (basis_cols, solution, final_matrix) in enumerate(all_solutions, 1):
                basis_vars = [f"x{j+1}" for j in basis_cols]
                print(f"Решение {i}:")
                print(f"  Базисные переменные: {', '.join(basis_vars)}")
                print(f"  Векторные решения: {vector_to_str(solution)}")
                print("  Финальная матрица (каноническая форма):")
                print_matrix(final_matrix)
                print()

    except FileNotFoundError as e:
        print(f"Ошибка: файл не найден — {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Ошибка данных: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Неопознанная ошибка: {e}", file=sys.stderr)
        raise


if __name__ == "__main__":
    main()
