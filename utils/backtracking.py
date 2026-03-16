def rezolva_tsp_backtracking(n: int, matrice: list[list[int]]) -> tuple[list[int], int]:
    """TSP exact prin backtracking.

    Args:
        n: Număr orașe.
        matrice: Matricea distanțelor.

    Returns:
        (traseu_optim, cost_minim).
    """
    best = [float("inf"), []]
    viz = [False] * n
    viz[0] = True

    def dfs(nod: int, cost: int, traseu: list[int]) -> None:
        if cost >= best[0]:
            return
        if len(traseu) == n:
            total = cost + matrice[nod][0]
            if total < best[0]:
                best[0] = total
                best[1] = traseu + [0]
            return
        for nxt in range(n):
            if viz[nxt]:
                continue
            viz[nxt] = True
            dfs(nxt, cost + matrice[nod][nxt], traseu + [nxt])
            viz[nxt] = False

    dfs(0, 0, [0])
    if not best[1]:
        return [], int(10**18)
    return best[1], int(best[0])
