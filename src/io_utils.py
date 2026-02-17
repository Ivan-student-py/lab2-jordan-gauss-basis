from .fraction import Fraction
import os


def read_matrix_from_file(filepath: str) -> list[list[Fraction]]:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Файл не найден: {filepath}")

    matrix = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue

            try:
                parts = [part for part in line.split() if part]
                if not parts:
                    continue

                row = [Fraction(int(part)) for part in parts]
                matrix.append(row)

            except ValueError as e:
                raise ValueError(
                    f"Ошибка в строке {line_num}: '{line}'. Некорректное число.") from e

    if not matrix:
        raise ValueError("Файл пуст или не содержит данных.")

    n_cols = len(matrix[0])
    for i, row in enumerate(matrix):
        if len(row) != n_cols:
            raise ValueError(
                f"Несогласованное количество столбцов в строке {i+1}.")

    return matrix
