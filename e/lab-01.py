
# Given values
total_bw_khz = 33_000        # 33 MHz = 33,000 kHz
simplex_bw = 25              # simplex channel = 25 kHz
duplex_bw = simplex_bw * 2   # duplex channel = 50 kHz
control_bw_khz = 1_000       # 1 MHz = 1000 kHz

# Calculating total channels
total_channels = total_bw_khz // duplex_bw
control_channels_total = control_bw_khz // duplex_bw

# Ask user for cluster sizes (example: 4 7 12)
cluster_input = input("Enter cluster sizes separated by spaces (e.g. 4 7 12): ")

# Convert input text to a list of numbers
cluster_sizes = [int(x) for x in cluster_input.split()]


# Loop through each cluster size and calculate results
for N in cluster_sizes:
    channels_per_cell = total_channels // N
    voice_per_cell = (total_channels - control_channels_total) // N
    control_per_cell = channels_per_cell - voice_per_cell

    print("For cluster size N =", N)
    print("  Channels per cell:", channels_per_cell)
    print("  Voice channels per cell:", voice_per_cell)
    print("  Control channels per cell:", control_per_cell)
    print("-------------------------------------------")
