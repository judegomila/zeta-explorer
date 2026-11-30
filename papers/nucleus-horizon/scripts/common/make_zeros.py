"""Write the first N ordinates of the nontrivial zeros of zeta as a float64 .npy file.

Several scripts take such a file as an argument (the paper used the first 10^6 zeros, 8 MB,
heights 14.13 to 600269.7; the file is not stored in the repository).

usage:
  make_zeros.py odlyzko <zeros6 text file> N out.npy
      Converts Odlyzko's table of the first 2,001,052 zeros (one ordinate per line), from
      https://www-users.cse.umn.edu/~odlyzko/zeta_tables/ (file zeros6), to .npy.
  make_zeros.py compute N out.npy
      Computes the zeros with mpmath.zetazero (about 10 zeros per second at low height;
      meant for small N, for tests).
"""
import sys
import numpy as np

def main():
    mode = sys.argv[1]
    if mode == 'odlyzko':
        src, n, out = sys.argv[2], int(sys.argv[3]), sys.argv[4]
        vals = []
        with open(src) as f:
            for line in f:
                s = line.strip()
                if not s: continue
                try: vals.append(float(s))
                except ValueError: continue
                if len(vals) == n: break
        g = np.array(vals)
    elif mode == 'compute':
        import mpmath as mp
        n, out = int(sys.argv[2]), sys.argv[3]
        mp.mp.dps = 20
        g = np.array([float(mp.zetazero(k).imag) for k in range(1, n + 1)])
    else:
        raise SystemExit(__doc__)
    assert len(g) == n, (len(g), n)
    np.save(out, g); print(out, len(g), g[0], g[-1])

if __name__ == '__main__':
    main()
