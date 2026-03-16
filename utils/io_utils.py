import os


def citeste_matrice(cale_fisier: str) -> tuple[int, list[list[int]]]:
    """Citește N și matricea dintr-un fișier.

    Args:
        cale_fisier: Calea către fișier.

    Returns:
        (n, matrice).

    Raises:
        FileNotFoundError: Dacă fișierul nu există.
        ValueError: Dacă formatul este invalid.
    """
    if not os.path.exists(cale_fisier):
        raise FileNotFoundError(f"Fișier inexistent: {cale_fisier}")

    with open(cale_fisier, "r", encoding="utf-8") as f:
        linii = [linie.strip() for linie in f if linie.strip()]

    if not linii:
        raise ValueError("Fișier gol.")

    try:
        n = int(linii[0])
    except ValueError as e:
        raise ValueError("Prima linie trebuie să fie un int (N).") from e

    if len(linii) - 1 < n:
        raise ValueError("Număr insuficient de linii pentru matrice.")

    matrice: list[list[int]] = []
    for i in range(n):
        valori = linii[i + 1].split()
        if len(valori) != n:
            raise ValueError(f"Linia {i + 2} trebuie să aibă {n} valori.")
        matrice.append([int(x) for x in valori])

    return n, matrice


def salveaza_rezultat(cale_fisier: str, traseu: list[int], cost: int) -> None:
    """Salvează traseul și costul într-un fișier.

    Args:
        cale_fisier: Calea fișierului de ieșire.
        traseu: Lista nodurilor (include revenirea la start).
        cost: Costul total.

    Returns:
        None

    Raises:
        OSError: Dacă scrierea eșuează.
    """
    with open(cale_fisier, "w", encoding="utf-8") as f:
        f.write(f"Traseu: {traseu}\n")
        f.write(f"Cost: {cost}\n")
