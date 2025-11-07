# Problem 6: Power Conversion and Free-Space Path Loss Calculation
# Beginner-friendly version – uses only built-in math library

import math

def main():
    # --- Given values ---
    Pt_watts = 50           # Transmit power (W)
    freq_mhz = 900          # Frequency (MHz)
    distance1 = 100         # Distance 1 (m)
    distance2 = 10_000      # Distance 2 (m)
    c = 3e8                 # Speed of light (m/s)
    Gt = 1                  # Transmit antenna gain
    Gr = 1                  # Receive antenna gain
    L = 1                   # System loss

    # --- (a) Transmit power conversions ---
    Pt_dbm = 10 * math.log10(Pt_watts * 1000)   # W → mW → dBm
    Pt_dbw = 10 * math.log10(Pt_watts)          # W → dBW

    # --- (b) Wavelength ---
    freq_hz = freq_mhz * 1e6
    wavelength = c / freq_hz                    # λ = c / f

    # --- (c) Received power at 100 m ---
    Pr1_watts = (Pt_watts * Gt * Gr * wavelength**2) / ((4 * math.pi * distance1)**2 * L)
    Pr1_dbm = 10 * math.log10(Pr1_watts * 1000)  # convert to dBm

    # --- (d) Received power at 10 km ---
    path_loss_diff = 20 * math.log10(distance2 / distance1)
    Pr2_dbm = Pr1_dbm - path_loss_diff

    # --- Display results ---
    print("----- Problem 6: Power Calculations -----")
    print("Transmit Power: ", Pt_watts, "W")
    print("Transmit Power in dBm: ", round(Pt_dbm, 2), "dBm")
    print("Transmit Power in dBW: ", round(Pt_dbw, 2), "dBW")
    print("Wavelength: ", round(wavelength, 4), "m")
    print("Received Power at 100 m: ", round(Pr1_dbm, 2), "dBm")
    print("Received Power at 10 km: ", round(Pr2_dbm, 2), "dBm")

if __name__ == "__main__":
    main()
