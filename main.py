import os

# Bidirectional bitset BFS: each maze becomes one big integer, one bit per
# cell, with a zero (wall) column padded on both sides so left/right shifts
# never wrap. Expanding a whole BFS layer is four big-int shifts done in C,
# which beats per-cell Python loops on every maze shape in the rules (open
# grids, serpentines with thousands of layers, unreachable pockets).
# The two searches expand alternately, one layer each, so the first time a
# new layer touches the other side's visited set, da + db is the distance.

# '.' 'S' 'E' must become '1'; build the full table once.
_t = bytearray(b"0" * 256)
for _c in b".SE":
    _t[_c] = 49
TABLE = bytes(_t)


def solve(data):
    toks = data.split()
    if not toks:
        return b""
    t = int(toks[0])
    i = 1
    out = []
    append = out.append
    table = TABLE
    for _ in range(t):
        r = int(toks[i]); c = int(toks[i + 1]); i += 2
        w = c + 2
        mask = 0
        start = -1
        goal = -1
        for row in range(r):
            line = toks[i]; i += 1
            if start < 0:
                s = line.find(83)
                if s >= 0:
                    start = row * w + s + 1
            if goal < 0:
                e = line.find(69)
                if e >= 0:
                    goal = row * w + e + 1
            mask = (mask << w) | int(b"0" + line.translate(table) + b"0", 2)
        total = r * w
        fa = 1 << (total - 1 - start)
        fb = 1 << (total - 1 - goal)
        va = fa; vb = fb; da = 0; db = 0; ans = -1
        while fa and fb:
            da += 1
            fa = ((fa << 1) | (fa >> 1) | (fa << w) | (fa >> w)) & mask & ~va
            if fa & vb:
                ans = da + db; break
            va |= fa
            if not fa: break
            db += 1
            fb = ((fb << 1) | (fb >> 1) | (fb << w) | (fb >> w)) & mask & ~vb
            if fb & va:
                ans = da + db; break
            vb |= fb
        append(str(ans))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
