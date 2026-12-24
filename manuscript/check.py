"""Exact examples of Laplacian gaps. Use Python 3.9+ with SymPy."""
from math import isqrt
from sympy import Matrix, Poly, eye, ones, symbols, zeros

x = symbols('x')


def laplacian(n, edges, mean):
    assert len(edges) == len(set(edges)) and 2*len(edges) == n*mean
    L = zeros(n)
    for i, j in edges:
        assert 0 <= i < j < n
        L[i, i] += 1
        L[j, j] += 1
        L[i, j] = L[j, i] = -1
    p = Poly(L.charpoly(x).as_expr(), x)
    assert p.nth(0) == 0 and p.nth(1) != 0  # connected
    return p


def bipartite(N, edges, d):
    assert all(0 <= i < N and 0 <= j < N for i, j in edges)
    return laplacian(2*N, [(i, N+j) for i, j in edges], d)


def above(p, t):
    # For a real-rooted polynomial, sign variations count positive
    # roots exactly by applying Descartes' rule at both x and -x.
    coeff = [v for v in p.shift(t).all_coeffs() if v]
    return sum(1 for a, b in zip(coeff, coeff[1:]) if a*b < 0)


def gap(name, p, d, g):
    lo, hi = d-g, d+g
    assert p.eval(lo) == 0 or p.eval(hi) == 0
    inside = above(p, lo) + above(Poly(p.as_expr().subs(x, -x), x), -hi) - p.degree()
    assert inside == 0
    print(f'{name}: {p.degree()} vertices, {p.degree()*d//2} edges, mean {d}, gap {g}')


def clique(n, d):
    k = (3 + isqrt(9 + 4*n*(d-2)))//2
    b = (n*(d-2) - k*(k-3))//2 + 1
    assert 1 <= b <= k and min(k, n-k) >= 2*d-1
    edges = [(i, j) for i in range(k) for j in range(i+1, k)]
    edges.extend((k, j) for j in range(k+1, n))
    edges.extend((i, k) for i in range(b))
    gap('Clique and star', laplacian(n, edges, d), d, d-1)


def stars(d, n, g):
    a = isqrt((d-2)*n+1)
    k, b = a+1, (d-2)*n+3-a*a
    edges = [(i, j) for i in range(k) for j in range(k)]
    for t in range(k+1, n):
        edges.extend([(k, t), (t, k)])
    for t in range(b//2):
        edges.append((k, t))
    for t in range(b-b//2):
        edges.append((t, k))
    assert 2 <= b <= 2*k
    gap('Two stars', bipartite(n, edges, d), d, g)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    for q in range(2, 6):
        clique(2*(q*q+q+1), q+1)
    stars(4, 13, 2)
    stars(5, 21, 4)
    stars(6, 31, 5)
    S = {0, 1, 3, 8, 12, 18}
    B = Matrix(31, 31, lambda i, j: int((i+j) % 31 in S))
    assert B*B.T == 5*eye(31) + ones(31) == B.T*B
    P = bipartite(31, [(i, j) for i in range(31) for j in range(31) if B[i, j]], 6)
    assert P == Poly(x*(x-12)*((x-6)**2-5)**30, x)
    print('Order-five plane: 62 vertices, 186 edges, mean 6, gap sqrt(5)')
    edges = [(i, j) for i in range(6) for j in range(6)]
    for i in range(25):
        for h in range(3):
            j = (i+h) % 6
            edges.extend([(6+i, j), (j, 6+i)])
    gap('Cyclic attachments', bipartite(31, edges, 6), 6, 3)
