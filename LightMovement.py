def move(i: int, t: int, points: list, total_frames) -> tuple:
    p1 = points[i]
    p0 = points[i -1]

    x = p0[0] + (p1[0] - p0[0]) * t/total_frames
    y = p0[1] + (p1[1] - p0[1]) * t/total_frames

    return x, y

