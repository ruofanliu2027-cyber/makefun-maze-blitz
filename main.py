import os

# Cell encoding after translation: 0 open, 1 wall (also padding and the
# newline at each row end), 2 visited from S, 3 visited from E.  Testing
# `if not v` for an open cell is the fastest check in the inner loop.


def expand(g, front, w, mark, other):
    """Expand one BFS layer; return the next frontier, or None on meeting
    the other search.  The first meeting is always optimal: the other
    cell met must lie in the other frontier (an already-expanded cell
    would have produced an earlier meeting), and any shorter S-E path
    would already have forced a meeting, so the caller can stop at once
    with distance da + db + 1."""
    nxt = []
    app = nxt.append
    for x in front:
        y = x - 1
        v = g[y]
        if not v:
            g[y] = mark
            app(y)
        elif v == other:
            return None
        y = x + 1
        v = g[y]
        if not v:
            g[y] = mark
            app(y)
        elif v == other:
            return None
        y = x - w
        v = g[y]
        if not v:
            g[y] = mark
            app(y)
        elif v == other:
            return None
        y = x + w
        v = g[y]
        if not v:
            g[y] = mark
            app(y)
        elif v == other:
            return None
    return nxt


def main():
    env = os.environ
    idir = env.get("MAKEFUN_INPUT_DIR", "/input")
    odir = env.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(idir) if n.endswith(".in")][0]
    fd = os.open(idir + "/" + name, os.O_RDONLY)
    data = os.read(fd, 1048576)
    os.close(fd)
    # One C-speed pass encodes every maze; digits, spaces and newlines
    # pass through unchanged, so the headers still parse as bytes.
    data = data.translate(bytes.maketrans(b".#SE", b"\x00\x01\x02\x03"))
    i = 0
    t = 0
    while data[i] != 10:
        t = t * 10 + data[i] - 48
        i += 1
    i += 1
    out = []
    app = out.append
    for _ in range(t):
        r = 0
        while data[i] != 32:
            r = r * 10 + data[i] - 48
            i += 1
        i += 1
        c = 0
        while data[i] != 10:
            c = c * 10 + data[i] - 48
            i += 1
        i += 1
        # Stride c+1 keeps the row-ending newline (value 10, not open)
        # as a wall between rows; padded rows of walls guard the top
        # and bottom, so neighbour offsets need no bounds checks.
        w = c + 1
        size = r * w
        g = bytearray(b"\x01" * w)
        g += data[i:i + size]
        g += b"\x01" * w
        i += size
        fa = [g.find(2)]
        fb = [g.find(3)]
        da = 0
        db = 0
        ans = -1
        # Bidirectional BFS, always expanding the smaller frontier:
        # open grids search about half the area of a one-way BFS, a
        # walled-in pocket exhausts after a few layers, and corridors
        # are walked from both ends at once.
        while fa and fb:
            if len(fa) <= len(fb):
                fa = expand(g, fa, w, 2, 3)
                if fa is None:
                    ans = da + db + 1
                    break
                da += 1
            else:
                fb = expand(g, fb, w, 3, 2)
                if fb is None:
                    ans = da + db + 1
                    break
                db += 1
        app(str(ans))
    fd = os.open(odir + "/" + name[:-3] + ".out",
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, ("\n".join(out) + "\n").encode())
    os.close(fd)
    os.chmod(odir + "/" + name[:-3] + ".out", 0o644)
    os._exit(0)


main()
