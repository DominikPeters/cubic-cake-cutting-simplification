"""Integer checks of the transfer examples in exchange.md.

The small tables vary the listed count independently to exercise menu
parities. Large scalar examples use the actual count on perfect powers.
Run with Python 3.10+ and assertions enabled. No external packages.
"""


def menu_table(k, listed):
    assert k % 16 == 0 and listed >= 2
    s = k // 8
    high = k // 4 + (k - listed - k // 4) % 4
    low = listed + high
    nlow = k - low
    assert nlow >= s // 2 and nlow % 4 == 0
    plus = (listed + 1) // 2
    # In ticks per unit, the model uses alpha=(1000 k)^(-12).
    alpha = 80 * k**10
    unit = alpha * (1000 * k) ** 12
    beta = alpha // 10
    zeta = alpha // k**8
    premium = beta - zeta
    gap = 3 * alpha // (4 * k**4)
    assert gap < 2 * beta
    heavy = [2 * int(listed <= j < listed + s // 2) for j in range(k)]
    counts = [2 if j < plus or heavy[j] else 0 for j in range(k)]
    for j in range(listed, k):
        if not heavy[j] and sum(counts) < k:
            counts[j] = 1
    assert sum(counts) == k and sum(heavy) == s
    assert all(0 <= r <= x <= 2 for r, x in zip(heavy, counts))
    price = [r * beta for r in heavy]

    def offer_values(i):
        if i < listed:
            # Distinct q_i = 1/2 +/- (k+i)/(2 k^5)
            step = 3 * alpha * (k + i) // (8 * k**5)
            if i >= plus:
                step = -step
            return [3 * alpha + (2 * x - 2) * step for x in counts]
        value = beta if i < low else premium
        light, rem = divmod(3 * k * alpha - s * value, 2 * k)
        assert rem == 0 and light > 0
        return [2 * light + r * value for r in heavy]

    # Whole exchanges. Each price-paying holder receives an interval
    # having a common region and keeps all except the designated slice.
    source = list(range(k))
    for z in range(s // 2):
        a, b = listed + z, low + z
        source[a], source[b] = b, a
    assert sorted(source) == list(range(k))
    assert sum(i != j for i, j in enumerate(source)) == s
    assert all(not price[j] or source[j] >= low for j in range(k))
    assert 0 < 2 * beta < unit - 16 * beta
    whole = [unit - x for x in price]

    def partner(j):
        # Opposite pair in the same block of four, same sign.
        return low + ((j - low) ^ 2)

    def band(i, j):
        # Uniform value at all low sources except the two partners.
        x = 8 * beta
        if i >= low and (partner(i) - low) // 2 == (j - low) // 2:
            x += 4 * beta if (i - j) % 2 == 0 else -4 * beta
        return x

    checked = 0
    for i in range(k):
        values = offer_values(i)
        assert sum(values) == 3 * k * alpha
        assert values[i] - price[i] == max(v - h for v, h in zip(values, price))
        # Actual tiny exchanges on all low intervals. A low observer
        # pessimistically sees no removal at any heavy holder.
        tiny = [unit - (h if i < low else 0) for h in price]
        for j in range(low, k):
            assert partner(partner(j)) == j
            assert band(j, j) == 8 * beta
            tiny[j] += band(i, partner(j)) - band(i, j)
        assert sum(tiny[low:]) == nlow * unit
        if i >= low:
            assert tiny[i] == unit + 4 * beta
            assert max(tiny) == tiny[i]
        else:
            assert tiny == whole
        # The all-coded original family: a buyer's two public bands
        # differ by signed x_i, with the sign reversed on its mate.
        # Their order can change from pair to pair.
        def difference(j):
            if j < low:
                return 0
            label, parity = divmod(j - low, 2)
            return (-1)**(label + parity) * (label+3) * beta
        swap = [unit - (h if i < low else 0) for h in price]
        for j in range(low, k):
            positive = 1 if difference(j) > 0 else -1
            swap[j] += positive * difference(i)
        assert sum(swap[low:]) == nlow*unit
        assert swap[i] == (unit + abs(difference(i)) if i >= low else whole[i])
        for table in (whole, tiny, swap):
            for j in range(k):
                advantage = table[i] + values[i] - table[j] - values[j]
                assert advantage >= (gap if i < plus <= j else 0)
                checked += 1
    return checked


def asymptotic_arithmetic():
    # Representative values only. t is a test constant, not a bound
    # on the singular values of the existential matrix in the proof.
    tinv = 1024
    tests = 0
    for power in (8, 10, 14):
        k = 2 ** (20 * power)
        listed = 2 ** (19 * power)
        high = k // 4
        m = (k - listed - high) // 2
        s = k // 8
        alpha = 80 * k**10
        unit = alpha * (1000 * k) ** 12
        beta = alpha // 10
        zeta = alpha // k**8
        threshold = beta // k**4
        blur1 = 4 * zeta * k**3 * tinv
        blur2 = (2 * threshold + 16 * zeta) * k**3 * tinv
        assert 100 * blur1 < threshold and 100 * blur2 < beta
        # First-case endpoint and squaring estimates
        for target in (beta - zeta, unit // 2, unit - threshold):
            for z in (target - blur1, target + blur1):
                assert 4 * z * (unit - z) >= unit * threshold
                assert z * (unit - z) > 2 * unit * blur1
                tests += 1
        # delta=1/q
        for q in (2, 4, 8, 16, 64, 256):
            w = s * (q - 1) // q
            assert 4 * (m - 2 * w) >= m and high - s - w >= s // q
            assert 32 * q * blur2 < beta
            # A holder with too little coded mass must get nearly a
            # unit of foreign low material. Even a lone untouched mate
            # cannot release much, by comparison to untouched H light.
            assert 4 * q * (threshold + 2 * beta + zeta) < unit
            eta = unit // (2 ** (5 * power))
            released = threshold + 2 * zeta + eta
            assert 16 * q * k * released < s * unit
            # Consequent upper bound on K from the recipient budget.
            max_bad = (w * unit + k * released) * (2 * q) // ((4 * q - 1) * unit)
            assert max_bad < s // 2 - s // (4 * q)
            # Final aggregate displacement, before and after tilt.
            minimum = unit // (4 * q)
            for a in (minimum, unit // 2, unit - beta + zeta):
                assert a + blur2 <= unit - beta // 2
                assert a - blur2 - unit // (8 * q) >= unit // (16 * q)
                assert 32 * q * blur2 < beta
                tests += 1
    return tests


def rotation_table(k, listed):
    """All-coded class, with integer hundredths on actual rotations."""
    s = k // 8
    high = k // 4 + (k - listed - k // 4) % 6
    low = listed + high
    m = (k - low) // 2
    assert m % 3 == 0 and m >= 3
    plus = (listed + 1) // 2
    alpha = 400 * k**10
    unit = alpha * (1000 * k) ** 12
    beta = alpha // 10
    zeta = alpha // k**8
    lam = unit // k**3
    gap = 3 * alpha // (4 * k**4)
    strips = 2 * beta
    heavy = [2 * int(listed <= j < listed + s // 2) for j in range(k)]
    counts = [2 if j < plus or heavy[j] else 0 for j in range(k)]
    for j in range(listed, k):
        if not heavy[j] and sum(counts) < k:
            counts[j] = 1
    assert sum(counts) == k and sum(heavy) == s

    n = 1
    while 3**n < m:
        n += 1
    words = []
    for a in range(m // 3):
        # Representatives have most significant digit zero.
        words.extend(tuple((a // 3**r + shift) % 3 for r in range(n))
                     for shift in range(3))
    assert len(words) == m == len(set(words))
    for r in range(n):
        assert all(sum(w[r] == t for w in words) == m // 3 for t in range(3))
    trim = 3 * n * lam // 2
    assert trim * (3*n + 1) < unit - strips
    active = range(low, k, 2)
    assert len(active) == m
    checks = 0
    for i in range(k):
        if i < listed:
            step = 3 * alpha * (k + i) // (8 * k**5)
            if i >= plus:
                step = -step
            offers = [3 * alpha + (2 * x - 2) * step for x in counts]
        else:
            premium = beta if i < low else beta - zeta
            light = (3 * k * alpha - s * premium) // (2 * k)
            offers = [2 * light + r * premium for r in heavy]
        assert sum(offers) == 3 * k * alpha
        values = [unit + x for x in offers]
        if i < low:
            for j in range(k):
                values[j] -= heavy[j] * beta
            for j in active:
                values[j] -= trim
        else:
            row = (i - low) // 2
            sign = 1 if (i - low) % 2 == 0 else -1
            for j in range(k):
                if heavy[j]:
                    values[j] -= strips * (4 - sign) // 4
            increments = []
            for r, digit in enumerate(words[row]):
                # Entries given in hundredths. Add an allowed perturbation.
                f = [(0, 200, 100)[(t - digit) % 3] + ((row + r + t) % 3 - 1)
                     for t in range(3)]
                inc = [f[(t+1) % 3] - f[t] for t in range(3)]
                assert 198 <= inc[digit] <= 202 and sum(inc) == 0
                assert all(-102 <= inc[t] <= -98 for t in range(3) if t != digit)
                increments.append(inc)
            total = 0
            for j, word in zip(active, words):
                gain = sign * sum(increments[r][t] for r,t in enumerate(word))
                total += gain
                # Use adverse endpoint losses. For the same-sign comparison
                # the common cell differences must cancel exactly.
                loss = trim + (1 if i == j else -1) * (lam // 20)
                values[j] += gain * lam // 100 - loss
            assert total == 0
        for j in range(k):
            assert values[i] - values[j] >= (gap if i < plus <= j else 0)
            checks += 1
    return checks


def aggregate_code_arithmetic():
    checks = 0
    # Powers of two ensure k^(1/16) is integral. The prefactor is a
    # scalar stand-in for the asymptotic Gaussian operator estimate.
    for x in (10, 15, 20, 25):
        k = 2**(16*x)
        unit = (1000*k)**12 * 80*k**10
        alpha = 80*k**10
        beta = alpha//10
        zeta = alpha//k**8
        tinv = 2**x
        for q in (2, 8, 64):
            scalar = 16 * zeta * (1 + 1000*16*x*q*tinv)
            blur = scalar + 4*zeta*k**3*tinv + 3*zeta
            assert 100 * blur < beta
            for r in (1, 2):
                target = unit - r*beta
                assert target + blur <= unit - beta//2
                assert 4*(target-blur) >= 3*unit
                assert beta > 16*blur
                checks += 1
    return checks


if __name__ == "__main__":
    cases = 0
    comparisons = 0
    for size in range(16, 129, 16):
        for b in range(2, size // 4 + 1):
            comparisons += menu_table(size, b) + rotation_table(size, b)
            cases += 1
    print(f"{2*cases} tables, {comparisons} comparisons, "
          f"{asymptotic_arithmetic() + aggregate_code_arithmetic()} asymptotic arithmetic fixtures passed")
