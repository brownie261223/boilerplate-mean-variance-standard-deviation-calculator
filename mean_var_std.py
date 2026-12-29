import numpy as np


def calculate(numbers):
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(numbers).reshape(3, 3)

    def summarize(operation):
        return [
            operation(matrix, axis=0).tolist(),  # Por columnas
            operation(matrix, axis=1).tolist(),  # Por filas
            operation(matrix).item(),            # Toda la matriz
        ]

    return {
        "mean": summarize(np.mean),
        "variance": summarize(np.var),
        "standard deviation": summarize(np.std),
        "max": summarize(np.max),
        "min": summarize(np.min),
        "sum": summarize(np.sum),
    }
