"""Lay twisted strands along the centre line of a handwritten signature."""

from math import atan2, ceil, degrees, dist


TWIST = '''<defs>
  <g id="twist">
    <path fill="#881526" d="M-6 5Q-4-3 5-7Q9-6 7-3Q3 5-4 7Q-7 7-6 5Z"/>
    <path fill="#e43537" d="M-7 4Q-4-4 4-7Q8-7 6-3Q3 3-4 6Q-7 7-7 4Z"/>
    <path fill="#ff6555" d="M-6 2Q-4-4 4-7Q7-7 5-5Q1-5-6 2Z"/>
    <path fill="#bf222c" d="M-5 5Q2 3 6-3Q4 4-4 6Z"/>
    <path fill="none" stroke="#ffaf86" stroke-width="1.2" stroke-linecap="round" d="M-2-2L1-4"/>
  </g>
</defs>'''


def samples(points):
    start = points[0]
    yield start
    for segment in points[1:]:
        end = segment[-2:]
        if len(segment) == 2:
            yield end
        else:
            a, b = segment[:2], segment[2:4]
            length = dist(start, a) + dist(a, b) + dist(b, end)
            steps = ceil(length / 2)
            for step in range(1, steps + 1):
                t = step / steps
                u = 1 - t
                yield tuple(u**3 * p + 3*u*u*t * q + 3*u*t*t * r + t**3 * s
                            for p, q, r, s in zip(start, a, b, end))
        start = end


def yarn(points, size=1):
    # Keep the ply spacing constant even where the pen changes speed on a curve.
    vertices = iter(samples(points))
    x, y = next(vertices)
    gap = size * 8.4
    remaining = 0
    pieces = []
    for nx, ny in vertices:
        length = dist((x, y), (nx, ny))
        if length == 0:
            continue
        while remaining < length:
            a = degrees(atan2(ny - y, nx - x))
            tx = x + (nx - x) * remaining / length
            ty = y + (ny - y) * remaining / length
            pieces.append(f'<use href="#twist" transform="translate({tx:.1f} {ty:.1f}) '
                          f'rotate({a:.0f}) scale({size})"/>')
            remaining += gap
        remaining -= length
        x, y = nx, ny

    d = 'M' + ' '.join(map(str, points[0]))
    for segment in points[1:]:
        d += ('L' if len(segment) == 2 else 'C') + ' '.join(map(str, segment))
    core = f'<path d="{d}" fill="none" stroke="#ad2028" stroke-width="{size*13.5:.2f}" stroke-linejoin="round"/>'
    return core + ''.join(pieces)


SIGNATURE = [
    (-12, 142),
    # V
    (47, 198, 108, 158, 130, 79), (148, 10, 91, 5, 94, 75),
    (97, 143, 116, 237, 152, 237), (198, 237, 284, 16, 241, 20),
    (202, 24, 210, 178, 275, 186),
    # e
    (321, 192, 365, 132, 328, 132), (288, 132, 248, 235, 294, 237),
    (337, 239, 370, 165, 383, 127),
    # r
    (386, 145, 433, 132, 437, 145), (443, 163, 389, 237, 431, 237),
    # s
    (466, 237, 521, 130, 527, 126), (502, 159, 562, 209, 519, 233),
    (494, 247, 466, 226, 480, 216), (503, 200, 522, 274, 603, 135),
    # i
    (586, 176, 547, 237, 593, 237), (619, 237, 641, 190, 666, 158),
    # o
    (684, 135, 711, 121, 727, 142), (751, 173, 701, 254, 659, 234),
    (615, 212, 681, 106, 720, 136), (705, 170, 765, 179, 791, 127),
    # r
    (794, 148, 845, 131, 846, 146), (849, 161, 793, 238, 841, 237),
    (880, 236, 925, 130, 961, 151), (996, 172, 943, 222, 906, 244),
]
