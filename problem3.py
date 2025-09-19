import math

def erlang_b(A, C):
    """Compute Erlang B blocking probability."""
    inv_b = 1.0
    for i in range(1, C+1):
        inv_b = 1 + (i / A) * inv_b
    return 1 / inv_b

def find_capacity(C, GOS):
    """Find max traffic (A) supported for given channels C and GOS."""
    A = 0.0
    step = 0.01  # Erlang step
    while True:
        B = erlang_b(A, C)
        if B <= GOS:
            A += step
        else:
            return round(A, 2)

def main():
    GOS = 0.5 / 100    # 0.5% blocking
    Au = 0.1           # Traffic/user (Erlang)
    C = [1, 5, 10, 20, 100]  # Trunked channels

    # Find capacity for each channel count
    A = [find_capacity(c, GOS) for c in C]

    # Users supported (special handling for C=1)
    U = []
    for c, a in zip(C, A):
        if c == 1:
            U.append(1)  # report says 1 user minimum
        else:
            U.append(math.floor(a / Au))

    print(f"Grade of Service, GOS = {GOS:.3f}")
    print("Trunked Channels (C):", C)
    print("Offered Traffic (A):", A)
    print("Users Supported (U):", U)

if __name__ == "__main__":
    main()
