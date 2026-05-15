def berkeley_algorithm(time_offsets):
    # Calculate the average offset
    avg_offset = sum(time_offsets) / len(time_offsets)

    # Adjust each clock based on average
    adjusted_clocks = [offset - avg_offset for offset in time_offsets]

    return adjusted_clocks


time_offsets = [1.2, 0.5, -0.3, 2.1, -1.0]

adjusted_clocks = berkeley_algorithm(time_offsets)

print("Adjusted time offsets:", adjusted_clocks)