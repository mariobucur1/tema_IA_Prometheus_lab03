import os
import random
import sys


_libs = os.path.join(os.path.dirname(__file__), "libs")
if os.path.isdir(_libs):
    sys.path.insert(0, _libs)

from simpleai.search import SearchProblem, hill_climbing_random_restarts


class TSPHillClimbing(SearchProblem):
    """TSP pentru simpleai (stare = permutare).

    Args:
        n: Număr orașe.
        matrice: Matrice distanțe.
    """

    def __init__(self, n: int, matrice: list[list[int]]):
        """Inițializează problema.

        Args:
            n: Număr orașe.
            matrice: Matrice distanțe.
        """
        self.n = n
        self.matrice = matrice
        stare = list(range(1, n))
        random.shuffle(stare)
        super().__init__(tuple(stare))

    def actions(self, state: tuple[int, ...]) -> list[tuple[int, int]]:
        """Generează swap-uri (i, j).

        Args:
            state: Permutarea curentă.

        Returns:
            Lista de swap-uri.
        """
        act: list[tuple[int, int]] = []
        for i in range(len(state)):
            for j in range(i + 1, len(state)):
                act.append((i, j))
        return act

    def result(self, state: tuple[int, ...], action: tuple[int, int]) -> tuple[int, ...]:
        """Aplică un swap.

        Args:
            state: Starea curentă.
            action: (i, j).

        Returns:
            Starea nouă.
        """
        i, j = action
        lst = list(state)
        lst[i], lst[j] = lst[j], lst[i]
        return tuple(lst)

    def value(self, state: tuple[int, ...]) -> int:
        """Returnează -cost (maximizare).

        Args:
            state: Starea curentă.

        Returns:
            Scorul (negativul costului).
        """
        traseu = (0,) + state + (0,)
        cost = 0
        for i in range(len(traseu) - 1):
            cost += self.matrice[traseu[i]][traseu[i + 1]]
        return -cost

    def generate_random_state(self) -> tuple[int, ...]:
        """Stare aleatoare pentru restart.

        Returns:
            Permutare nouă.
        """
        stare = list(range(1, self.n))
        random.shuffle(stare)
        return tuple(stare)


def rezolva_tsp_hc(n: int, matrice: list[list[int]], reporniri: int) -> tuple[list[int], int]:
    """TSP aproximativ prin hill climbing cu restarturi.

    Args:
        n: Număr orașe.
        matrice: Matrice distanțe.
        reporniri: Număr restarturi.

    Returns:
        (traseu, cost).
    """
    problem = TSPHillClimbing(n, matrice)
    sol = hill_climbing_random_restarts(problem, restarts_limit=reporniri)
    traseu = [0] + list(sol.state) + [0]
    cost = -problem.value(sol.state)
    return traseu, cost
