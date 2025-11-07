import math

def main():
    hte = 100  # base station height (m)
    hre = 2    # mobile antenna height (m)
    fc = 900   # frequency (MHz)
    d = 4      # distance (km)

    a_hre = (3.2 * (math.log10(11.75 * hre))**2) - 4.97

    Lp = (69.55 + 26.16*math.log10(fc)
          - 13.82*math.log10(hte)
          - a_hre
          + (44.9 - 6.55*math.log10(hte)) * math.log10(d))

    print(f"Mobile Correction factor for urban areas: {a_hre:.2f} dB")
    print(f"The path loss in urban areas: {Lp:.2f} dB")

if __name__ == "__main__":
    main()