import aoc_lube

aoc_year = 2023
aoc_day = 24
input = aoc_lube.fetch(aoc_year, aoc_day).strip().split("\n")
minW = 200000000000000
maxW = 400000000000000


def get_data():
    P = []
    for row in input:
        s1 = row.split(" @ ")
        p = [int(x) for x in s1[0].split(", ")]
        v = [int(x) for x in s1[1].split(", ")]
        P.append({"p": p, "v": v})
    return P


def part1():
    import sympy as sp

    P = get_data()
    output = 0
    for i, p1 in enumerate(P):
        apx, apy, apz = p1["p"]
        avx, avy, avz = p1["v"]
        for p2 in P[i + 1:]:
            bpx, bpy, bpz = p2["p"]
            bvx, bvy, bvz = p2["v"]
            ta, tb = sp.symbols('ta'), sp.symbols('tb')
            eq1 = sp.Eq(apx + avx * ta, bpx + bvx * tb)
            eq2 = sp.Eq(apy + avy * ta, bpy + bvy * tb)
            intersection_time = sp.solve((eq1, eq2), (ta, tb))
            if len(intersection_time) == 2:
                if intersection_time[tb] > 0 and intersection_time[ta] > 0:
                    aixp = apx + avx * intersection_time[ta]
                    aiyp = apy + avy * intersection_time[ta]
                    bixp = bpx + bvx * intersection_time[tb]
                    biyp = bpy + bvy * intersection_time[tb]
                    if minW <= aixp <= maxW and minW <= aiyp <= maxW and minW <= bixp <= maxW and minW <= biyp <= maxW:
                        output += 1
    return output


def part1_z3():
    from z3 import Real, Solver, is_int_value, is_rational_value

    P = get_data()
    output = 0
    for i, p1 in enumerate(P):
        apx, apy, apz = p1["p"]
        avx, avy, avz = p1["v"]
        for p2 in P[i + 1:]:
            bpx, bpy, bpz = p2["p"]
            bvx, bvy, bvz = p2["v"]
            ta, tb = Real('ta'), Real('tb')
            s = Solver()
            s.add(apx + avx * ta == bpx + bvx * tb)
            s.add(apy + avy * ta == bpy + bvy * tb)
            t = s.check()
            m = s.model()
            if t.r == -1:
                continue
            tav, tbv = 0, 0
            if is_rational_value(m[ta]) and is_rational_value(m[tb]):
                tav = m[ta].as_fraction().numerator / m[ta].as_fraction().denominator
                tbv = m[tb].as_fraction().numerator / m[tb].as_fraction().denominator
            elif is_int_value(m[ta]) and is_rational_value(m[tb]):
                tav = int(m[ta].as_string())
                tbv = int(m[tb].as_string())
            if tav > 0 and tbv > 0:
                aixp, aiyp = apx + avx * tav, apy + avy * tav
                bixp, biyp = bpx + bvx * tbv, bpy + bvy * tbv
                if minW <= aixp <= maxW and minW <= aiyp <= maxW and minW <= bixp <= maxW and minW <= biyp <= maxW:
                    output += 1
    return output


def part1_equations():
    P = get_data()
    output = 0
    for i, p1 in enumerate(P):
        ap1x, ap1y, ap1z = p1["p"]
        avx, avy, avz = p1["v"]
        ap2x, ap2y = ap1x + avx, ap1y + avy
        for p2 in P[i + 1:]:
            bp1x, bp1y, bp1z = p2["p"]
            bvx, bvy, bvz = p2["v"]
            bp2x, bp2y = bp1x + bvx, bp1y + bvy
            den = ((ap1x - ap2x) * (bp1y - bp2y) - (ap1y - ap2y) * (bp1x - bp2x))
            if den != 0:
                ix = ((ap1x * ap2y - ap1y * ap2x) * (bp1x - bp2x) - (ap1x - ap2x) * (bp1x * bp2y - bp1y * bp2x)) / den
                iy = ((ap1x * ap2y - ap1y * ap2x) * (bp1y - bp2y) - (ap1y - ap2y) * (bp1x * bp2y - bp1y * bp2x)) / den
                validA = (ix > ap1x) == (ap2x > ap1x)
                validB = (ix > bp1x) == (bp2x > bp1x)
                if minW <= ix <= maxW and minW <= iy <= maxW and validA and validB:
                    output += 1
    return output


def part2():
    from z3 import Int, Solver

    P = get_data()
    px, py, pz = Int('px'), Int('py'), Int('pz')
    vx, vy, vz = Int('vx'), Int('vy'), Int('vz')
    E = []
    for i, p1 in enumerate(P):
        apx, apy, apz = p1["p"]
        avx, avy, avz = p1["v"]
        ti = Int(f't{i}')
        E.append(apx + avx * ti == px + vx * ti)
        E.append(apy + avy * ti == py + vy * ti)
        E.append(apz + avz * ti == pz + vz * ti)
    s = Solver()
    s.add(E)
    s.check()
    m = s.model()
    return int(m[px].as_string()) + int(m[py].as_string()) + int(m[pz].as_string())


if __name__ == "__main__":
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)