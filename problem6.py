import math

def main():
    pt = 50      # Transmit power in W
    fc = 900     # Carrier frequency in MHz
    gt = 1       # Tx antenna gain
    gr = 1       # Rx antenna gain
    d = 100      # Distance in meters
    L = 1        # System loss factor

    # Correct wavelength (λ = c / f)
    lam = 3e8 / (fc * 1e6)   # = 0.333 m at 900 MHz

    # (a) Transmit power in dBm
    tr_dBm = math.ceil(10 * math.log10(pt * 1000))
    # (b) Transmit power in dBW
    tr_dBW = math.ceil(10 * math.log10(pt))

    # (c) Received power at 100 m (Friis free-space model)
    c = ((pt * gt * gr * (lam ** 2)) / (((4 * math.pi) ** 2) * (d ** 2) * L)) * 1000
    Pr = 10 * math.log10(c)

    # (d) Received power at 10 km (scale from 100 m)
    d2 = Pr + (20 * math.log10(100 / 10000))

    print(f"(a) Transmit power: {tr_dBm} dBm")
    print(f"(b) Transmit power: {tr_dBW} dBW")
    print(f"(c) Rx power at 100 m: {Pr:.2f} dBm")
    print(f"(d) Rx power at 10 km: {d2:.2f} dBm")

if __name__ == "__main__":
    main()
