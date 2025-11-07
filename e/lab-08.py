import math

def main():
    fc = 1.8   # frequency in GHz
    hb = 20    # base station height (m)
    d = math.sqrt(20**2 + 30**2) / 1000  # distance in km

    Lp = (135.41
          + 12.49 * math.log10(fc)
          - 4.99 * math.log10(hb)
          + (46.84 - 2.34 * math.log10(hb)) * math.log10(d))

    print(f"The T-R separation distance: {d:.3f} km")
    print(f"The path loss in high-rise urban areas: {Lp:.2f} dB")

if __name__ == "__main__":
    main()