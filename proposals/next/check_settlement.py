"""Finite rational checks for settlement.md. Run with Python 3.10+.

These exercise local numerical implications. They do not simulate the entire
cake protocol or certify its query bound. No inputs or packages are needed.
"""
from fractions import Fraction as F
from itertools import product


def grid(n):
    return tuple(F(i, n) for i in range(n + 1))


def composition():
    count = 0
    for t, first, final in product(grid(16), repeat=3):
        if final > first:
            continue
        # The witness can be removed by the second child. It suffices that
        # the second matching trails it by at most t times the final account.
        lead = (2 - t) * first - (first - final) - t * final
        assert lead == (1 - t) * (first + final)
        assert lead >= (2 - 2 * t) * final
        assert lead >= -t * final
        count += 1
    # No cake was spent. Subtracting an entire first tail regardless of
    # the returned residue would fail to establish the two-tail guard.
    t = F(1, 32)
    assert (2 - t) - 1 - t < 2 - 2 * t
    return count


def indicator():
    count = 0
    for raw, c, s, alpha, actual, ref_c in product(grid(4), repeat=6):
        if s > raw or s + c == 0:
            continue
        # A target in the reference row. The other row's actual grant
        # need not have the prescribed fraction of its calibration value.
        grant = c * actual
        u = s + c
        delta = abs(grant - alpha * c) / u
        c_gap = abs(c / u - ref_c)
        grant_gap = abs(grant / u - alpha * ref_c)
        assert delta <= grant_gap + alpha * c_gap
        assert delta <= 2 * max(c_gap, grant_gap)
        count += 1
    # The failed grant's own indicator can agree exactly between rows.
    # Here C alone supplies the separating indicator.
    alpha, ref_c, c, s, grant = F(1, 2), F(1, 2), F(3, 4), F(1, 4), F(1, 4)
    assert grant / (s + c) == alpha * ref_c
    assert grant != alpha * c and c / (s + c) != ref_c
    return count


def prefix():
    count = 0
    for j in range(4, 60):
        a = F(1, 2**j)
        reference = a / (1 + a)
        for direction in (-1, 0, 1):
            share = reference + direction * a / 8
            value = share / (1 - share)  # units of C
            assert a / 2 <= value <= 2 * a
            count += 1
    return count


def probe_diagnostics():
    count = 0
    for k, power, position in product((2, 3, 5, 17, 1000), (1, 8), grid(8)):
        n = 1000 * k
        inner = F(1, n**power)
        u, copies = inner / n**6, 16 * k
        a = u / copies
        # Only these upper envelopes are used here. The actual protocol
        # may need still smaller magnitudes for other obligations.
        small = a / (1000 * k)
        error = small
        x = a / (1 + a) + (2 * position - 1) * a / 8
        z = x / (1 - x)
        assert inner - copies * z > error
        assert 8 * small <= a
        assert u / (8 * k) == 2 * a
        gap = z - error - 4 * small
        assert gap > a / 3
        # Two t <= 1, nu <= 1, at most four times 'small' in E/C.
        total = k * ((1 + 1 + 2) * 4 * small + error)
        assert total < a / 8 and gap - total > a / 8
        count += 1
    return count


def failed_compensation():
    count = 0
    measured = restored = 0
    coords = [(x, y) for x, y in product(grid(4), repeat=2) if x + y <= 1]
    for (x0, y0), (x1, y1), theta in product(
        coords, coords, (F(1, 12), F(1, 4), F(1, 3))
    ):
        if not 0 < y0 <= x0:
            continue
        weight = y0 / x0
        if abs(y1 - weight * x1) <= theta:
            continue
        rx, ry = min(x0, x1), min(y0, y1)
        spare = 1 - rx - ry
        width = max(abs(x1 - x0), abs(y1 - y0))
        assert spare >= width > theta / 2
        for x, y in ((x0, y0), (x1, y1)):
            assert rx <= x and ry <= y and x + y <= 1
        for d in (theta / 4, theta / 8):
            shares = (d * theta / 100, d / 4, d / 2, d, 2 * d, F(1))
            for z0, z1, null_union in product(shares, shares, (False, True)):
                # Normalize U separately to one. A positive row with
                # null new union has z=0 and a fully positive old account.
                points = [(z0, z0 * x0, z0 * y0), (z1, z1 * x1, z1 * y1)]
                if null_union:
                    points.append((F(0), F(0), F(0)))
                widths = [max(col) - min(col) for col in zip(*points)]
                if max(widths) >= d * theta / 8:
                    measured += 1
                else:
                    assert max(z0, z1) < d
                    for z, _, _ in points:
                        s = 1 - z
                        added = z / spare
                        assert added <= 2 * d * s / spare <= s
                    restored += 1
                count += 1
    assert measured > 0 and restored > 0
    return count


def successful_screen():
    count = 0
    small = significant = 0
    for rho, e in product((F(1, 8), F(1, 64)), (F(1, 100), F(1, 1000))):
        threshold = rho * e
        fractions = (F(0), threshold / 2, threshold, 3 * threshold / 2, F(1))
        for s0, s1, a, b in product(fractions, fractions, grid(4), grid(4)):
            if abs(s0 - s1) > threshold:
                continue
            # U is one. The held density may differ from row to row.
            for s, t in ((s0, a), (s1, b)):
                density = rho + (1 - rho) * t
                raw = s / density
                physical = 1 - s + raw
                if min(s0, s1) >= threshold:
                    assert 1 - s <= s / threshold
                    significant += 1
                else:
                    assert raw <= 2 * e
                    assert 1 <= physical <= 1 + 2 * e
                    assert raw / physical <= 2 * e
                    small += 1
                count += 1
    assert small > 0 and significant > 0
    return count


def funded_or_calibrated():
    count = 0
    funded = calibrated = 0
    for e, rho, c3, tax in product(
        (F(1, 100), F(1, 1000)), (F(1, 8), F(1, 64)), (1, 3), (10, 1000)
    ):
        lam = rho * e
        trigger = F(1, 100 * c3 * tax)
        for s, ratio, share, delta in product(
            (F(0), lam, 2 * lam),
            (F(1), F(c3 + 1, 2), F(c3)) if c3 > 1 else (F(1),),
            (F(0), F(1, 1000), F(1, 100), F(1, 2), F(1)),
            (-tax * trigger, F(0), tax * trigger),
        ):
            # Reserve and calibration shares in the attaining row, U=1.
            reserve = share * (1 - s)
            c = 1 - s - reserve
            signal = ratio * reserve / (c3 * tax)
            assert tax * signal <= reserve <= c3 * tax * signal
            if reserve and signal >= trigger * c:
                raw = s / rho
                physical = 1 - s + raw
                assert signal / physical >= trigger / 3
                funded += 1
            else:
                other_reserve = reserve + delta
                if not 0 <= other_reserve <= 1 - 2 * lam:
                    continue
                other_c = 1 - 2 * lam - other_reserve
                assert other_reserve <= 2 * c3 * tax * trigger
                assert other_c >= F(1, 2)
                assert other_reserve / tax <= 4 * c3 * trigger * other_c
                assert (2 * lam / rho) / other_c <= 4 * e
                calibrated += 1
            count += 1
    assert funded > 0 and calibrated > 0
    return count


def signed_moments():
    count = 0
    for nu, total, rate, edge, t, sign, err in product(
        (F(1, 2), F(1, 10**8)), grid(4), grid(4), (0, 1),
        (F(0), F(1, 8)), (-1, 1), (-1, 0, 1)
    ):
        if edge and rate != 1:
            continue
        signed = sign * (1 - rate) + (2 * t - 2 * edge) * rate
        assert -2 <= signed <= 1
        target = (signed + 2 + nu / 2) / 4
        realized = (target + err * nu / 16) * total
        assert 0 <= realized <= total
        excess = 4 * realized - 2 * total - signed * total
        assert nu * total / 4 <= excess <= 3 * nu * total / 4
        count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    checks = (
        composition, indicator, prefix, probe_diagnostics,
        failed_compensation, successful_screen, funded_or_calibrated,
        signed_moments,
    )
    total = 0
    for check in checks:
        cases = check()
        total += cases
        print(f"{check.__name__:<25} {cases:>7,}")
    print(f"{'total':<25} {total:>7,}")
