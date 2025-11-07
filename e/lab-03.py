# Problem 3: Number of users supported for 0.5% blocking probability

# Given values
gos = 0.005              # Grade of Service (0.5%)
traffic_per_user = 0.1   # Erlangs per user

# From Erlang B table (for 0.5% GOS)
# C = number of channels, A = offered traffic (Erlangs)
channels = [1, 5, 10, 20, 100]
offered_traffic = [0.05, 1.13, 3.96, 11.10, 80.9]

# Print headings
print("Trunked Channels | Offered Traffic (Erlangs) | Users Supported")
print("--------------------------------------------------------------")

# Loop through each case and calculate users
for i in range(len(channels)):
    C = channels[i]
    A = offered_traffic[i]

    users = A / traffic_per_user    # U = A / Au

    if users < 1:
        users = 1

    # Display result, rounded neatly
    print(f"{C:16d} | {A:25.2f} | {int(users):15d}")


