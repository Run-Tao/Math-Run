"""Generate a local numerical zeta-zero table. No network access or assumed data."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import mpmath as mp


def root(j):
    mp.mp.dps = 24
    value = mp.im(mp.zetazero(j))
    residual = abs(mp.siegelz(value))
    if residual > mp.mpf('1e-16'):
        raise ArithmeticError(f"Hardy Z residual at index {j}")
    return mp.nstr(value, 22), float(residual)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=1400)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--out", type=Path, default=Path(__file__).with_name("zeros.txt"))
    args = parser.parse_args()
    if min(args.count, args.workers) < 1:
        raise ValueError("positive count and workers required")
    maximum = last = 0.
    with ProcessPoolExecutor(max_workers=args.workers) as pool, args.out.open("w", encoding="ascii") as f:
        for j, (g, err) in enumerate(pool.map(root, range(1, args.count+1), chunksize=5), 1):
            if float(g) <= last:
                raise ArithmeticError("non-monotone zeros")
            last = float(g)
            maximum = max(err, maximum)
            print(g, file=f)
            if j % 200 == 0 or j == args.count:
                f.flush()
                print(j, "height", g, "max residual", maximum, flush=True)
