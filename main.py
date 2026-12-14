import os
import sys


def max_clique(adj, n):
    """Exact maximum clique size of graph with bitmask adjacency adj[0..n-1]."""
    # Greedy lower bound: one pass, always taking the candidate with
    # the most neighbours still available. (Benchmarked: extra passes
    # cost more CPU than the pruning they buy at n <= 40.)
    order = sorted(range(n), key=lambda v: -adj[v].bit_count())
    cand = (1 << n) - 1
    best = 0
    while cand:
        bv = -1
        bd = -1
        c = cand
        while c:
            lsb = c & -c
            v = lsb.bit_length() - 1
            d = (adj[v] & cand).bit_count()
            if d > bd:
                bd = d
                bv = v
            c ^= lsb
        best += 1
        cand &= adj[bv]
    if best == n:
        return best

    def color_sort(p):
        # Greedy coloring; returns (vertices, colors) colors nondecreasing.
        classes = []  # bitmask per color class
        colored = []
        for v in p:
            av = adj[v]
            for i, cm in enumerate(classes):
                if not (cm & av):
                    classes[i] = cm | (1 << v)
                    colored.append((i + 1, v))
                    break
            else:
                classes.append(1 << v)
                colored.append((len(classes), v))
        colored.sort()
        return [v for _, v in colored], [c for c, _ in colored]

    sys.setrecursionlimit(10000)

    def expand(depth, cand, colors):
        nonlocal best
        for i in range(len(cand) - 1, -1, -1):
            if depth + colors[i] <= best:
                return
            v = cand[i]
            av = adj[v]
            newp = [u for u in cand[:i] if (av >> u) & 1]
            if newp:
                nc, ncol = color_sort(newp)
                if depth + 1 + ncol[-1] > best:
                    expand(depth + 1, nc, ncol)
            elif depth + 1 > best:
                best = depth + 1

    cand, colors = color_sort(order)
    expand(0, cand, colors)
    return best


def mis_size(adj, verts_mask, n):
    """Maximum independent set size for induced subgraph on verts_mask.

    adj: global bitmasks. Reductions: isolated vertex joins the set;
    a leaf joins the set and removes itself and its neighbour.
    Remaining core is solved as max clique on the complement.
    """
    total = 0
    remaining = verts_mask
    while remaining:
        # find an isolated or leaf vertex in the remaining graph
        reduced = False
        m = remaining
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            nb = adj[v] & remaining
            d = nb.bit_count()
            if d == 0:
                total += 1
                remaining ^= lsb
                reduced = True
                break
            if d == 1:
                total += 1
                remaining &= ~(lsb | nb)
                reduced = True
                break
            m ^= lsb
        if not reduced:
            break
    if not remaining:
        return total
    verts = []
    m = remaining
    while m:
        lsb = m & -m
        verts.append(lsb.bit_length() - 1)
        m ^= lsb
    k = len(verts)
    if k == 1:
        return total + 1
    pos = {v: i for i, v in enumerate(verts)}
    full = (1 << k) - 1
    comp = [0] * k
    for i, v in enumerate(verts):
        nb = adj[v] & remaining
        mask = 0
        while nb:
            lsb = nb & -nb
            mask |= 1 << pos[lsb.bit_length() - 1]
            nb ^= lsb
        comp[i] = full & ~mask & ~(1 << i)
    return total + max_clique(comp, k)


def solve_graph(n, adj):
    if n == 0:
        return 0
    # Split into connected components; MIS adds over components.
    unseen = (1 << n) - 1
    mis = 0
    while unseen:
        lsb = unseen & -unseen
        comp = lsb
        frontier = lsb
        while frontier:
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                nxt |= adj[b.bit_length() - 1]
                f ^= b
            frontier = nxt & unseen & ~comp
            comp |= frontier
        unseen &= ~comp
        mis += mis_size(adj, comp, n)
    return n - mis


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    data = None
    out_path = None
    try:
        names = [x for x in os.listdir(in_dir) if x.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        out_path = os.path.join(out_dir, name[:-3] + ".out")
    else:
        data = sys.stdin.buffer.read()

    nums = list(map(int, data.split()))
    answers = []
    if nums:
        t = nums[0]
        idx = 1
        for _ in range(t):
            if idx + 1 >= len(nums):
                break
            n = nums[idx]
            m = nums[idx + 1]
            idx += 2
            adj = [0] * n
            for _ in range(m):
                u = nums[idx]
                v = nums[idx + 1]
                idx += 2
                if u != v:
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            answers.append(str(solve_graph(n, adj)))
    text = "\n".join(answers)
    if text:
        text += "\n"
    if out_path is not None:
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        with open(out_path, "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
