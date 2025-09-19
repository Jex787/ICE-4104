import math, ast

def main():
    try:
        cluster_sizes = ast.literal_eval(input('Enter Cluster Sizes with [ ] around Them : '))
    except Exception:
        print("Invalid input. Example: [4, 7, 12]")
        return

    bw = 33000              # Total BW in kHz (33 MHz)
    sim_ch_bw = 25          # Simplex channel BW (kHz)
    dup_ch_bw = 2 * sim_ch_bw   # Duplex channel BW (kHz)
    t_ch = bw // dup_ch_bw      # Total available duplex channels (660)
    cc_bw = 1000                # Control-channel BW (kHz)
    t_cc = cc_bw // dup_ch_bw   # Total control channels (20)

    for N in cluster_sizes:
        ch_per_cell = t_ch // N                  # Channels per cell
        vc = (t_ch - t_cc) // N                  # Voice channels per cell
        cc_per_cell = ch_per_cell - vc           # Control channels per cell

        print(f'For Cluster size N = {N}')
        print('-------------------------')
        print(f'Total number of channels per cell : {ch_per_cell} channels')
        print(f'Voice Channel : {vc} channels')
        print(f'Control Channel : {cc_per_cell} channels\n')

if __name__ == "__main__":
    main()
