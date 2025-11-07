# Problem 2: Frequency Reuse and Cluster Size Calculation
# Goal: Find suitable cluster size (N) for required S/I = 15 dB
# Uses only Python's built-in math and ast modules (no external libraries)

import math, ast

def main():
    # --- Step 1: Get user input for path loss exponents ---
    try:
        # Example input: [4, 3]
        exponents = ast.literal_eval(input("Enter Path Loss exponents inside [ ] (e.g. [4, 3]): "))
        if isinstance(exponents, (int, float)):     # handle single number
            exponents = [exponents]
    except Exception:
        print("Invalid input! Example: [4, 3] or just 4")
        return

    # --- Step 2: Given values ---
    required_SI = 15      # required S/I in dB
    io = 6                # number of co-channel interfering cells

    # --- Step 3: Process each path loss exponent ---
    for n in exponents:
        # Start with cluster size N = 7
        N = 7
        Q = math.sqrt(3 * N)
        SI = 10 * math.log10((Q ** n) / io)

        # If not enough S/I, increase cluster size to N = 12
        if SI < required_SI:
            N = 12
            Q = math.sqrt(3 * N)
            SI = 10 * math.log10((Q ** n) / io)

        # --- Step 4: Display results ---
        print("\nFor path loss exponent n =", n)
        print("------------------------------")
        print("Cluster size (N):", N)
        print("Frequency reuse ratio (Q):", round(Q, 3))
        print("Signal-to-Interference ratio (S/I):", round(SI, 2), "dB")

        if SI >= required_SI:
            print("✅ Acceptable (meets or exceeds 15 dB)")
        else:
            print("❌ Not acceptable (below 15 dB)")

# --- Step 5: Run program ---
if __name__ == "__main__":
    main()
