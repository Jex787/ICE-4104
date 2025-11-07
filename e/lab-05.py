# Problem 5: Cellular System Capacity Calculation

def main():
    # --- Given values ---
    total_area = 1300          # city area in square miles
    cell_radius = 4            # miles
    total_bandwidth = 40_000_000   # Hz (40 MHz)
    channel_bandwidth = 60_000     # Hz (60 kHz)
    reuse_factor = 7               # 7-cell reuse pattern
    GOS = 0.02                     # Grade of Service = 2%
    traffic_per_user = 0.03        # Erlangs per user

    # --- (a) Number of cells ---
    # Area of one hexagonal cell: A = 2.5981 * R^2
    cell_area = 2.5981 * (cell_radius ** 2)
    num_cells = total_area / cell_area

    # --- (b) Channels per cell ---
    channels_per_cell = total_bandwidth / (channel_bandwidth * reuse_factor)

    # --- (c) Traffic intensity per cell (from Erlang B table for GOS = 2%) ---
    traffic_per_cell = 84   # Erlangs per cell (given in problem)

    # --- (d) Maximum carried traffic ---
    max_carried_traffic = num_cells * traffic_per_cell

    # --- (e) Total number of users ---
    total_users = max_carried_traffic / traffic_per_user

    # --- (f) Mobiles per channel ---
    total_channels = total_bandwidth / channel_bandwidth
    mobiles_per_channel = total_users / total_channels

    # --- (g) Theoretical maximum simultaneous users ---
    simultaneous_users = channels_per_cell * num_cells
   
    # --- Display results (rounded for clarity) ---
    print("----- Problem 5: Cellular System Capacity -----")
    print("Number of cells:                 ", round(num_cells))
    print("Channels per cell:               ", round(channels_per_cell))
    print("Traffic intensity per cell:      ", traffic_per_cell, "Erlangs")
    print("Maximum carried traffic:         ", round(max_carried_traffic), "Erlangs")
    print("Total users (GOS 2%):            ", round(total_users))
    print("Total channels in system:        ", round(total_channels))
    print("Mobiles per channel:             ", round(mobiles_per_channel))
    print("Theoretical simultaneous users:  ", round(simultaneous_users))
   
# Run the program
if __name__ == "__main__":
    main()
