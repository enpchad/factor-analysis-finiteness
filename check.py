"""Optional exact arithmetic checks for the repeated-class examples in Section 3 of Paper.pdf. Standard library only."""
from fractions import Fraction as F


def psd_rank(matrix):
    """Exact symmetric elimination, allowing zero pivots only on zero rows."""
    a = [row[:] for row in matrix]
    n = len(a)
    assert all(a[i][j] == a[j][i] for i in range(n) for j in range(n))
    rank = 0
    for i in range(n):
        pivot = a[i][i]
        assert pivot >= 0
        if not pivot:
            assert not any(a[i][i:])
            continue
        rank += 1
        for j in range(i + 1, n):
            if a[j][i]:
                scale = a[j][i] / pivot
                for l in range(i + 1, n):
                    a[j][l] -= scale * a[i][l]
    return rank


def check_case(k, m, q, table=None):
    c = F(1, 10)
    r = k - m
    s = r + 3
    n = m * s
    assert 2 <= m <= k and F(1, m) < q < F(1, m - 1)
    assert n == max(2 * k + 2, (k + 3) ** 2 // 4)
    indices = range(n)
    classes = [i // s for i in indices]
    block = [[c * (int(a == b) - q) for b in range(m)] for a in range(m)]
    data = [[F(1) if i == j else block[classes[i]][classes[j]]
             for j in indices] for i in indices]
    assert psd_rank(data) == n
    row_sum = sum(map(abs, data[0])) - 1
    assert row_sum < 1 and all(sum(map(abs, row)) == 1 + row_sum for row in data)
    assert all(sum(row) == c * (1 - m * q) < 0 for row in block)
    assert all(block[a][a] - block[a][(a + 1) % m] == c for a in range(m))
    assert all(data[a * s][b * s + 1] == block[a][b]
               for a in range(m) for b in range(m))
    # Solve the common projection by symmetry and recover its squared length.
    reduced = [row[1:] for row in block[1:]]
    assert psd_rank(reduced) == m - 1
    coeff = -c * q / sum(reduced[0])
    assert all(sum(row) * coeff == -c * q for row in reduced)
    p2 = coeff ** 2 * sum(map(sum, reduced))
    delta = p2 - block[0][0]
    assert delta == c * (m * q - 1) / (1 - (m - 1) * q) > 0
    norm = p2 + (r + 1) * delta
    assert 0 < block[0][0] < norm < 1
    for deleted in indices:
        keep = [i for i in indices if i != deleted]
        # Off-diagonal entries stay unchanged. Set only the common-part diagonal.
        gram = [[data[i][j] for j in keep] for i in keep]
        for j, i in enumerate(keep):
            gram[j][j] = norm if classes[i] == classes[deleted] else block[0][0]
        assert psd_rank(gram) == k
        assert all(0 <= gram[j][j] < 1 for j in range(n - 1))
    row = (block[0][0], block[0][1], row_sum, p2, delta, norm)
    if table is not None:
        assert row == tuple(map(F, table.split()))
        assert c * (1 - m * q) == F(-1, 50)
    print("k=%d m=%d n=%d" % (k, m, n), *(str(x) for x in row),
          "| positive definite input, all %d deletions checked" % n)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python without -O.")
    check_case(3, 3, F(2, 5), "3/50 -1/25 9/25 4/25 1/10 13/50")
    check_case(4, 4, F(3, 10), "7/100 -3/100 41/100 27/100 1/5 47/100")
    check_case(5, 4, F(3, 10))
    check_case(6, 4, F(3, 10))
    print("All checks passed.")
