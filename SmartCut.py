import sys
import math

EPS = 1e-6

def pts_close(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1]) < EPS

def line_from_pts(p1, p2):
    # Returns normalized (a, b, c) for ax + by + c = 0
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    a, b = -dy, dx
    norm = math.hypot(a, b)
    a /= norm
    b /= norm
    c = -(a * p1[0] + b * p1[1])
    return (a, b, c)

def signed_dist(line, p):
    return line[0] * p[0] + line[1] * p[1] + line[2]

def reflect_pt(line, p):
    d = signed_dist(line, p)
    return (p[0] - 2.0 * d * line[0], p[1] - 2.0 * d * line[1])

def reflect_poly(poly, line):
    # Keep positive side (d >= -EPS), reflect negative side (d < -EPS)
    res = []
    m = len(poly)
    for i in range(m):
        p1 = poly[i]
        p2 = poly[(i + 1) % m]
        d1 = signed_dist(line, p1)
        d2 = signed_dist(line, p2)

        if d1 >= -EPS:
            pt = p1
        else:
            pt = reflect_pt(line, p1)
        if not res or not pts_close(res[-1], pt):
            res.append(pt)

        # If edge strictly crosses the fold line, add intersection point
        if (d1 > EPS and d2 < -EPS) or (d1 < -EPS and d2 > EPS):
            t = d1 / (d1 - d2)
            inter = (p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1]))
            if not res or not pts_close(res[-1], inter):
                res.append(inter)

    if len(res) > 1 and pts_close(res[0], res[-1]):
        res.pop()

    # Remove collinear vertices
    cleaned = []
    k = len(res)
    for i in range(k):
        prev_p = res[(i - 1) % k]
        curr_p = res[i]
        next_p = res[(i + 1) % k]
        cross = (curr_p[0] - prev_p[0]) * (next_p[1] - curr_p[1]) - (curr_p[1] - prev_p[1]) * (next_p[0] - curr_p[0])
        if abs(cross) > EPS:
            cleaned.append(curr_p)
    return cleaned

def get_symmetry_axes(poly):
    # A convex polygon (square, rectangle, or right isosceles triangle) has symmetry axes
    # passing through its centroid and either vertices or edge midpoints.
    m = len(poly)
    cx = sum(p[0] for p in poly) / m
    cy = sum(p[1] for p in poly) / m
    center = (cx, cy)

    candidates = []
    for i in range(m):
        candidates.append(poly[i])
        p_next = poly[(i + 1) % m]
        candidates.append(((poly[i][0] + p_next[0]) * 0.5, (poly[i][1] + p_next[1]) * 0.5))

    axes = []
    for target in candidates:
        if pts_close(center, target):
            continue
        line = line_from_pts(center, target)
        # Canonicalize normal direction to avoid duplicate opposite axes
        if line[0] < -EPS or (abs(line[0]) <= EPS and line[1] < -EPS):
            line = (-line[0], -line[1], -line[2])

        if any(abs(line[0] - ax[0]) < EPS and abs(line[1] - ax[1]) < EPS and abs(line[2] - ax[2]) < EPS for ax in axes):
            continue

        # Verify that reflecting every vertex of poly lands on an existing vertex of poly
        valid_axis = True
        for p in poly:
            rp = reflect_pt(line, p)
            if not any(pts_close(rp, q) for q in poly):
                valid_axis = False
                break
        if valid_axis:
            axes.append(line)
    return axes

def mid(p1, p2):
    return ((p1[0] + p2[0]) * 0.5, (p1[1] + p2[1]) * 0.5)

def norm_seg(p1, p2):
    if p1[0] > p2[0] + EPS or (abs(p1[0] - p2[0]) <= EPS and p1[1] > p2[1] + EPS):
        p1, p2 = p2, p1
    return (round(p1[0], 5), round(p1[1], 5), round(p2[0], 5), round(p2[1], 5))

def solve():
    raw = sys.stdin.read().split()
    if not raw:
        return

    n = int(raw[0])
    segs = []
    idx = 1
    for _ in range(n):
        x1, y1, x2, y2 = map(float, raw[idx:idx + 4])
        idx += 4
        segs.append(((x1, y1), (x2, y2)))

    # Identify the 4 segments forming the square boundary
    # Each boundary endpoint is shared by exactly 2 boundary segments
    deg = {}
    for p1, p2 in segs:
        for p in (p1, p2):
            key = (round(p[0], 5), round(p[1], 5))
            deg[key] = deg.get(key, 0) + 1

    boundary_segs = []
    cuts = []
    for p1, p2 in segs:
        k1 = (round(p1[0], 5), round(p1[1], 5))
        k2 = (round(p2[0], 5), round(p2[1], 5))
        if deg[k1] == 2 and deg[k2] == 2:
            boundary_segs.append((p1, p2))
        else:
            cuts.append((p1, p2))

    # Order the 4 boundary vertices into a polygon cycle
    poly = [boundary_segs[0][0], boundary_segs[0][1]]
    used = [True, False, False, False]
    while len(poly) < 4:
        last = poly[-1]
        for i in range(4):
            if used[i]:
                continue
            a, b = boundary_segs[i]
            if pts_close(last, a):
                used[i] = True
                if not pts_close(b, poly[0]):
                    poly.append(b)
                break
            elif pts_close(last, b):
                used[i] = True
                if not pts_close(a, poly[0]):
                    poly.append(a)
                break

    best_effort = len(cuts)

    # DFS over valid folds (a square can be folded at most ~8 times before area becomes tiny,
    # and optimal folds never exceed len(cuts))
    def dfs(cur_poly, cur_cuts, folds_used):
        nonlocal best_effort
        distinct_cuts = len({norm_seg(a, b) for a, b in cur_cuts})
        if folds_used + distinct_cuts < best_effort:
            best_effort = folds_used + distinct_cuts

        if folds_used + 1 >= best_effort or distinct_cuts <= 1:
            return

        axes = get_symmetry_axes(cur_poly)
        for line in axes:
            # Check if fold line cuts through the relative interior of any cut segment
            blocked = False
            for a, b in cur_cuts:
                da = signed_dist(line, a)
                db = signed_dist(line, b)
                if (da > EPS and db < -EPS) or (da < -EPS and db > EPS):
                    blocked = True
                    break
            if blocked:
                continue

            # Fold negative half onto positive half
            next_cuts = []
            for a, b in cur_cuts:
                da = signed_dist(line, a)
                db = signed_dist(line, b)
                na = reflect_pt(line, a) if da < -EPS else a
                nb = reflect_pt(line, b) if db < -EPS else b
                next_cuts.append((na, nb))

            next_poly = reflect_poly(cur_poly, line)
            dfs(next_poly, next_cuts, folds_used + 1)

    dfs(poly, cuts, 0)
    sys.stdout.write(str(best_effort))

if __name__ == '__main__':
    solve()
