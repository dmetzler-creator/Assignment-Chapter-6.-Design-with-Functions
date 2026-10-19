def time_to_peak(vertical_speed, gravity=-32):
    """
    Calculates the time required for an object to reach its maximum height.
    Formula derived from v = aT + V_0 where v = 0:
    0 = (gravity * T) + vertical_speed ==> T = -vertical_speed / gravity
    """
    return -vertical_speed / gravity


def maximum_height(vertical_speed, gravity=-32, initial_height=0):
    """
    Calculates the object's maximum height using the time_to_peak function.
    Formula: y = 1/2 * a * T^2 + V_0 * T + Y_0
    """
    t = time_to_peak(vertical_speed, gravity)
    height = (0.5 * gravity * (t ** 2)) + (vertical_speed * t) + initial_height
    return height


# Example usage:
if __name__ == "__main__":
    v0 = 64  # Initial vertical speed in ft/s
    g = -32  # Gravitational acceleration in ft/s²

    peak_time = time_to_peak(v0, g)
    max_h = maximum_height(v0, g)
    total_flight_time = peak_time * 2  # Time up equals time down (symmetric flight)

    print(f"Initial Speed: {v0} ft/s")
    print(f"Time to peak: {peak_time} seconds")
    print(f"Maximum height: {max_h} feet")
    print(f"Total flight time: {total_flight_time} seconds")

