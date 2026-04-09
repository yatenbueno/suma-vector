import numpy as np
import argparse
from time import time

def get_args(title):
    parser = argparse.ArgumentParser(description=title)
    parser.add_argument("--workers", type=int, default=4, help="Cantidad de workers/hilos")
    parser.add_argument("--complexity", type=int, default=500000000, help="Tamaño del vector (c)")
    return parser.parse_args()

def sum_elements(v):
    res = 0
    for e in v:
        res += e
    return res

def print_summary(title, p, c, result, elapsed):
    print("-" * 30)
    print(f"Implementación: {title}")
    print(f"Workers (p): {p}")
    print(f"Complejidad (c): {c}")
    print(f"Tiempo: {elapsed:.6f} segundos")
    print(f"Resultado: {result:.2f}")
    print("-" * 30)