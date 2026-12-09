import sys, os

WALL = 35  # ord('#')

def solve_one(rows, R, C):
    W = C + 2
    pad = b'#' * W
    grid = pad + b''.join(b'#' + row + b'#' for row in rows) + pad
    N = len(grid)
    s = grid.find(b'S')
    e = grid.find(b'E')
    if s < 0 or e < 0:
        return -1
    ds = [-1] * N
    de = [-1] * N
    ds[s] = 0
    de[e] = 0
    fs = [s]
    fe = [e]
    ls = 0
    le = 0
    best = None
    g = grid
    while fs and fe:
        if best is not None and ls + le >= best:
            break
        if len(fs) <= len(fe):
            new = []
            ap = new.append
            du = ls + 1
            for u in fs:
                v = u - 1
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        c = du + de[v]
                        if best is None or c < best:
                            best = c
                    else:
                        ds[v] = du
                        ap(v)
                v = u + 1
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        c = du + de[v]
                        if best is None or c < best:
                            best = c
                    else:
                        ds[v] = du
                        ap(v)
                v = u - W
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        c = du + de[v]
                        if best is None or c < best:
                            best = c
                    else:
                        ds[v] = du
                        ap(v)
                v = u + W
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        c = du + de[v]
                        if best is None or c < best:
                            best = c
                    else:
                        ds[v] = du
                        ap(v)
            fs = new
            ls += 1
        else:
            new = []
            ap = new.append
            du = le + 1
            for u in fe:
                v = u - 1
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        c = du + ds[v]
                        if best is None or c < best:
                            best = c
                    else:
                        de[v] = du
                        ap(v)
                v = u + 1
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        c = du + ds[v]
                        if best is None or c < best:
                            best = c
                    else:
                        de[v] = du
                        ap(v)
                v = u - W
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        c = du + ds[v]
                        if best is None or c < best:
                            best = c
                    else:
                        de[v] = du
                        ap(v)
                v = u + W
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        c = du + ds[v]
                        if best is None or c < best:
                            best = c
                    else:
                        de[v] = du
                        ap(v)
            fe = new
            le += 1
    return -1 if best is None else best

def solve_all(data):
    toks = data.split()
    if not toks:
        return []
    t = int(toks[0])
    i = 1
    out = []
    for _ in range(t):
        R = int(toks[i]); C = int(toks[i+1]); i += 2
        rows = toks[i:i+R]; i += R
        out.append(str(solve_one(rows, R, C)))
    return out

def main():
    inp = None
    outp = None
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    try:
        names = os.listdir(input_dir)
        ins = [n for n in names if n.endswith('.in')]
        if ins:
            inp = os.path.join(input_dir, ins[0])
            cid = ins[0][:-3]
            outp = os.path.join(output_dir, cid + '.out')
    except OSError:
        pass
    if inp is not None:
        with open(inp, 'rb') as f:
            data = f.read()
        res = solve_all(data)
        os.makedirs(output_dir, exist_ok=True)
        with open(outp, 'w') as f:
            f.write('\n'.join(res) + ('\n' if res else ''))
    else:
        data = sys.stdin.buffer.read()
        res = solve_all(data)
        sys.stdout.write('\n'.join(res) + ('\n' if res else ''))

if __name__ == '__main__':
    main()
