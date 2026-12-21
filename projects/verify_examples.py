"""Small exhaustive checks for General Research, lessons 13 to 15.
Run with Python 3.10+ using only the standard library. All inputs are invented.
"""
from collections import Counter
from itertools import combinations, permutations, product


def offsets(probes):
    """Remote clock minus local clock, in integer milliseconds."""
    if not probes or any(start > end for start, _, end in probes):
        raise ValueError("Expected nonempty, ordered local timing brackets")
    low = max(remote - end for start, remote, end in probes)
    high = min(remote - start for start, remote, end in probes)
    return (low, high) if low <= high else None


def nearest(a, b, tolerance):
    """Chronological A, nearest unused B, earlier timestamp wins ties."""
    remaining = list(b)
    matches = []
    for x in a:
        if not remaining:
            break
        y = min(remaining, key=lambda t: (abs(x-t), t))
        if abs(x-y) <= tolerance:
            matches.append((x, y))
            remaining.remove(y)
    return len(matches), sum(abs(x-y) for x, y in matches)


def ordered_score(a, b, tolerance):
    """Maximize count then minimize total absolute lag, preserving order."""
    row = [(0, 0)] * (len(b)+1)
    for x in a:
        prior, row = row, [(0, 0)]
        for j, y in enumerate(b, 1):
            best = max(prior[j], row[-1])
            lag = abs(x-y)
            if lag <= tolerance:
                count, negative_cost = prior[j-1]
                best = max(best, (count+1, negative_cost-lag))
            row.append(best)
    count, negative_cost = row[-1]
    return count, -negative_cost


def brute_score(a, b, tolerance):
    """Independent oracle. Enumerate even assignments that cross in time."""
    for size in range(min(len(a), len(b)), -1, -1):
        costs = []
        for left in combinations(a, size):
            for right in permutations(b, size):
                gaps = [abs(x-y) for x, y in zip(left, right)]
                if all(g <= tolerance for g in gaps):
                    costs.append(sum(gaps))
        if costs:
            return size, min(costs)


def match_experiment():
    counts = Counter()
    logs = list(combinations(range(9), 3))
    for a, b in product(logs, repeat=2):
        exact = ordered_score(a, b, 2)
        assert exact == brute_score(a, b, 2)
        greedy = nearest(a, b, 2)
        if greedy[0] < exact[0]:
            counts["fewer matches"] += 1
        elif greedy[1] > exact[1]:
            counts["same count, higher lag"] += 1
        else:
            assert greedy == exact
            counts["same score"] += 1
    return counts


def schedule_peaks():
    # Four independent jobs. Each intermediate is consumed exactly once.
    deps = {**dict.fromkeys("ABCD", ""), "E": "AB", "F": "CD", "G": "EF"}
    counts = Counter()
    for order in permutations(deps):
        live = set()
        peak = 0
        for task in order:
            inputs = set(deps[task])
            if not inputs <= live:
                break
            live.difference_update(inputs)
            live.add(task)
            peak = max(peak, len(live))
        else:
            assert live == {"G"}
            counts[peak] += 1
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so checks remain enabled")
    probes = [(100, 111, 108), (200, 210, 205), (300, 307, 303)]
    assert offsets(probes) == (5, 7)
    assert offsets(probes + [(400, 412, 404)]) is None
    assert offsets([(0, 2, 1), (1, 2, 2)]) == (1, 1)
    assert nearest([4, 6], [2, 5], 2) == (1, 1)
    assert ordered_score([4, 6], [2, 5], 2) == (2, 3)
    assert ordered_score([1, 4], [3], 2) == (1, 1)
    assert ordered_score([1, 1], [1, 1], 0) == (2, 0)
    assert ordered_score([], [1], 0) == (0, 0)
    results = match_experiment()
    peaks = schedule_peaks()
    assert results == {"same score": 5312, "same count, higher lag": 1016, "fewer matches": 728}
    assert peaks == {3: 32, 4: 48}
    print("Offset interval:", offsets(probes))
    print("Matching:", dict(results))
    print("Peak slots:", dict(sorted(peaks.items())))
