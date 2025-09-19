import math, ast

def main():
    try:
        pl_exponent = ast.literal_eval(input('Enter Path Loss exponent with [ ] around Them : '))
        if isinstance(pl_exponent, (int, float)):   # allow single number
            pl_exponent = [pl_exponent]
    except Exception:
        print("Invalid input. Example: [4, 3] or just 4")
        return

    r_si = 15  # Required S/I (dB)
    i0 = 6     # First-tier cochannel interferers

    for n in pl_exponent:
        # First check for N = 7
        N = 7
        Q = math.sqrt(3 * N)
        si = 10 * math.log10((Q ** n) / i0)

        # If not enough, try a bigger cluster size
        if si < r_si:
            i, j = 2, 2
            N = (i * i) + (i * j) + (j * j)  # = 12
            Q = math.sqrt(3 * N)
            si = 10 * math.log10((Q ** n) / i0)

        print(f"For n = {n}:")
        print(f"   Cluster size (N) : {N}")
        print(f"   Q (Reuse ratio)  : {Q:7.3f}")
        print(f"   S/I              : {si:7.3f} dB\n")

if __name__ == "__main__":
    main()
