import os
import random
import time

import matplotlib.pyplot as plt

from src.utils.backtracking import rezolva_tsp_backtracking
from hill_climbing_tsp import rezolva_tsp_hc


def genereaza_matrice_aleatoare(n: int, seed: int) -> list[list[int]]:
    """Generează matrice simetrică de distanțe.

    Args:
        n: Număr orașe.
        seed: Seed fix.

    Returns:
        Matricea n×n.
    """
    rng = random.Random(seed + n)
    m = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            d = rng.randint(1, 100)
            m[i][j] = d
            m[j][i] = d
    return m


def ruleaza_experiment(seed: int = 42, prag_bt: float = 30.0) -> str:
    """Rulează BT vs HC și salvează un grafic PNG.

    Args:
        seed: Seed pentru instanțe.
        prag_bt: Prag oprire backtracking (secunde).

    Returns:
        Calea PNG-ului.
    """
    valori_n_bt = [5, 7, 8, 10, 12]
    valori_n_hc = [5, 7, 8, 10, 12, 15, 20, 30, 50]

    timpi_bt: list[float] = []
    timpi_hc: list[float] = []
    n_bt_rulat: list[int] = []
    max_n_sub_prag: int | None = None

    for n in valori_n_bt:
        m = genereaza_matrice_aleatoare(n, seed)
        t0 = time.perf_counter()
        rezolva_tsp_backtracking(n, m)
        dt = time.perf_counter() - t0
        timpi_bt.append(dt)
        n_bt_rulat.append(n)
        if dt <= prag_bt:
            max_n_sub_prag = n
        else:
            break

    for n in valori_n_hc:
        m = genereaza_matrice_aleatoare(n, seed)
        rep = 10 if n <= 20 else 20
        t0 = time.perf_counter()
        rezolva_tsp_hc(n, m, rep)
        dt = time.perf_counter() - t0
        timpi_hc.append(dt)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    ax1.plot(n_bt_rulat, timpi_bt, "o-", label="Backtracking")
    ax1.plot(valori_n_hc, timpi_hc, "s-", label="Hill Climbing")
    ax1.set_xlabel("N")
    ax1.set_ylabel("Timp (s)")
    ax1.set_title("Scară liniară")
    ax1.grid(True)
    ax1.legend()

    ax2.semilogy(n_bt_rulat, timpi_bt, "o-", label="Backtracking")
    ax2.semilogy(valori_n_hc, timpi_hc, "s-", label="Hill Climbing")
    ax2.set_xlabel("N")
    ax2.set_ylabel("Timp (s)")
    ax2.set_title("Scară log")
    ax2.grid(True)
    ax2.legend()

    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    out = os.path.join(root, "comparare_performanta.png")
    plt.savefig(out)

    if max_n_sub_prag is not None:
        print(f"Max N BT sub {prag_bt}s: {max_n_sub_prag}")
    print(f"Salvat: {out}")
    return out


if __name__ == "__main__":
    ruleaza_experiment()
