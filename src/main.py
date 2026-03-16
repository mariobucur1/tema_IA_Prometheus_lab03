import argparse
import os
import sys

_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _root not in sys.path:
    sys.path.insert(0, _root)

from src.utils.backtracking import rezolva_tsp_backtracking
from src.utils.io_utils import citeste_matrice
from src.utils.performance import ruleaza_experiment
from hill_climbing_tsp import rezolva_tsp_hc


def main() -> None:
    """CLI pentru TSP (solve / benchmark).

    Args:
        None

    Returns:
        None
    """
    parser = argparse.ArgumentParser(prog="tsp_proiect")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_solve = sub.add_parser("solve")
    p_solve.add_argument("fisier_intrare")
    p_solve.add_argument("--algoritm", choices=["bt", "hc", "ambele"], default="ambele")
    p_solve.add_argument("--reporniri", type=int, default=10)
    p_solve.add_argument("--iesire")

    sub.add_parser("benchmark")

    args = parser.parse_args()

    if args.cmd == "benchmark":
        ruleaza_experiment()
        return

    n, matrice = citeste_matrice(args.fisier_intrare)

    rezultate: list[str] = []

    if args.algoritm in ("bt", "ambele"):
        traseu, cost = rezolva_tsp_backtracking(n, matrice)
        rezultate.append(f"Backtracking: cost={cost}, traseu={traseu}")
        print(rezultate[-1])

    if args.algoritm in ("hc", "ambele"):
        traseu, cost = rezolva_tsp_hc(n, matrice, args.reporniri)
        rezultate.append(f"HillClimbing: cost={cost}, traseu={traseu}")
        print(rezultate[-1])

    if args.iesire and rezultate:
        with open(args.iesire, "w", encoding="utf-8") as f:
            f.write("\n".join(rezultate) + "\n")


if __name__ == "__main__":
    main()
