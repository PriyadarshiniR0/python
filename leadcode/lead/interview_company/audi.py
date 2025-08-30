def to_minutes(time_str):
    h, m = map(int, time_str.split())
    return h * 60 + m

def max_revenue(events):
    # Convert time strings to minutes
    processed = []
    for start, end, revenue, name in events:
        processed.append((to_minutes(start), to_minutes(end), revenue, name))

    # Sort by end time
    processed.sort(key=lambda x: x[1])

    n = len(processed)
    dp = [(0, 0)] * n  # (max_revenue, total_time)
    dp[0] = (processed[0][2], processed[0][1] - processed[0][0])

    # Store previous index for reconstruction
    prev = [-1] * n

    for i in range(1, n):
        include_revenue = processed[i][2]
        include_time = processed[i][1] - processed[i][0]
        last = -1
        for j in range(i - 1, -1, -1):
            if processed[j][1] <= processed[i][0]:
                last = j
                break
        if last != -1:
            include_revenue += dp[last][0]
            include_time += dp[last][1]
        exclude_revenue, exclude_time = dp[i - 1]

        # Choose better option
        if include_revenue > exclude_revenue or (
            include_revenue == exclude_revenue and include_time < exclude_time
        ):
            dp[i] = (include_revenue, include_time)
            prev[i] = last
        else:
            dp[i] = (exclude_revenue, exclude_time)
            prev[i] = prev[i - 1]

    # Reconstruct selected companies
    selected = []
    i = n - 1
    while i >= 0:
        if i == 0 or dp[i] != dp[i - 1]:
            selected.append(processed[i][3])
            i = prev[i]
        else:
            i -= 1

    return selected[::-1]
