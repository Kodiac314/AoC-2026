from sys import argv
from collections import deque

PIPE_VERT = 1 << 0  # |
PIPE_HORZ = 1 << 1  # -
PIPE_F    = 1 << 2  # F
PIPE_7    = 1 << 3  # 7
PIPE_L    = 1 << 4  # L
PIPE_J    = 1 << 5  # J
ALL_PIPES = 0x3F

LF = PIPE_HORZ | PIPE_7 | PIPE_J
RT = PIPE_HORZ | PIPE_F | PIPE_L
UP = PIPE_VERT | PIPE_L | PIPE_J
DN = PIPE_VERT | PIPE_F | PIPE_7

DR = ((-1, 1), (0, 0), (1, 0), (1, 0), (-1, 0), (-1, 0))
DC = ((0, 0), (-1, 1), (0, 1), (0, -1), (0, 1), (0, -1))
PIPE_CHARS = ('|', '-', 'F', '7', 'L', 'J')
BASE_TIME = (2, 3, 5, 7, 11, 13)

CHAR_TO_MASK = {
    '#': 0,
    '|': PIPE_VERT,
    '-': PIPE_HORZ,
    'F': PIPE_F,
    '7': PIPE_7,
    'L': PIPE_L,
    'J': PIPE_J,
}


class DSU:
    __slots__ = ('parent', 'components')
    def __init__(self, n: int, active: int, parent=None):
        self.parent = list(range(n)) if parent is None else parent
        self.components = active

    def copy(self) -> "DSU":
        return DSU(0, self.components, self.parent.copy())

    def find(self, x: int) -> int:
        parent = self.parent
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def unite(self, a: int, b: int, allow_final_loop: bool) -> bool:
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return allow_final_loop and (self.components == 1)
        self.parent[rb] = ra
        self.components -= 1
        return True


def propagate(states: list[int], dsu: DSU, changed_seeds: list[int], stride: int) -> bool:
    q: deque[int] = deque()
    in_q = bytearray(len(states))
    offsets = (-1, 1, -stride, stride)

    def push(idx: int):
        if states[idx] != 0 and not in_q[idx]:
            in_q[idx] = 1
            q.append(idx)

    for seed in changed_seeds:
        push(seed)
        for off in offsets:
            push(seed + off)

    while q:
        u = q.popleft()
        in_q[u] = 0

        s = states[u]
        if s == 0:
            continue

        old_s = s
        lf_s = states[u - 1]
        rt_s = states[u + 1]
        up_s = states[u - stride]
        dn_s = states[u + stride]

        if not (lf_s & RT):
            s &= ~LF
        if not (rt_s & LF):
            s &= ~RT
        if not (up_s & DN):
            s &= ~UP
        if not (dn_s & UP):
            s &= ~DN

        req_lf = lf_s != 0 and (lf_s & ~RT) == 0
        req_rt = rt_s != 0 and (rt_s & ~LF) == 0
        req_up = up_s != 0 and (up_s & ~DN) == 0
        req_dn = dn_s != 0 and (dn_s & ~UP) == 0

        if (req_lf + req_rt + req_up + req_dn) > 2:
            return False

        if req_lf and req_rt:
            s &= PIPE_HORZ
        if req_lf and req_up:
            s &= PIPE_J
        if req_lf and req_dn:
            s &= PIPE_7
        if req_up and req_dn:
            s &= PIPE_VERT
        if req_up and req_rt:
            s &= PIPE_L
        if req_dn and req_rt:
            s &= PIPE_F

        if s == 0:
            return False

        states[u] = s

        if s != old_s:
            for off in offsets:
                push(u + off)

            # Check if `s` is a power of 2 (collapsed to 1 pipe state)
            if (s & (s - 1)) == 0:
                p = s.bit_length() - 1
                r, c = divmod(u, stride)
                for k in range(2):
                    v = (r + DR[p][k]) * stride + (c + DC[p][k])
                    ns = states[v]
                    if ns != 0 and (ns & (ns - 1)) == 0:
                        if not dsu.unite(u, v, True):
                            return False

    return True


def solve_mrv(states: list[int], dsu: DSU, M: int, N: int) -> list[int] | None:
    stride = N + 2
    best_idx = -1
    min_opts = 7

    for r in range(1, M + 1):
        row_offset = r * stride
        for c in range(1, N + 1):
            idx = row_offset + c
            s = states[idx]
            if s == 0:
                continue
            cnt = s.bit_count()
            if 1 < cnt < min_opts:
                min_opts = cnt
                best_idx = idx
                if min_opts == 2:
                    break
        if min_opts == 2:
            break

    if best_idx == -1:
        return states if dsu.components == 1 else None

    candidates = states[best_idx]
    r, c = divmod(best_idx, stride)

    for p in range(6):
        if not (candidates & (1 << p)):
            continue

        next_states = states.copy()
        next_dsu = dsu.copy()
        next_states[best_idx] = 1 << p

        valid_union = True
        for k in range(2):
            v = (r + DR[p][k]) * stride + (c + DC[p][k])
            ns = next_states[v]
            if ns != 0 and (ns & (ns - 1)) == 0:
                if not next_dsu.unite(best_idx, v, True):
                    valid_union = False
                    break

        if not valid_union:
            continue

        # Propagate the newly assigned cell immediately
        if not propagate(next_states, next_dsu, [best_idx], stride):
            continue

        res = solve_mrv(next_states, next_dsu, M, N)
        if res is not None:
            return res

    return None


def main(argc, argv):
    input_file = argv[1] if len(argv) == 2 else "input.txt"

    with open(input_file, "r", encoding="utf-8") as f:
        inpt = [line.rstrip("\r\n") for line in f if line.strip()]

    M = len(inpt)
    N = len(inpt[0])
    stride = N + 2
    grid_size = (M + 2) * stride

    states = [0] * grid_size
    total_circuit_cells = 0

    for r in range(1, M + 1):
        row_str = inpt[r - 1]
        row_offset = r * stride
        for c in range(1, N + 1):
            mask = CHAR_TO_MASK.get(row_str[c - 1], ALL_PIPES)
            states[row_offset + c] = mask
            if mask != 0:
                total_circuit_cells += 1

    dsu = DSU(grid_size, total_circuit_cells)

    non_empty_cells = []
    for r in range(1, M + 1):
        row_offset = r * stride
        for c in range(1, N + 1):
            u = row_offset + c
            s = states[u]
            if s != 0 and (s & (s - 1)) == 0:
                p = s.bit_length() - 1
                for k in range(2):
                    v = (r + DR[p][k]) * stride + (c + DC[p][k])
                    non_empty_cells.append(v)
                    ns = states[v]
                    if u < v and ns != 0 and (ns & (ns - 1)) == 0:
                        dsu.unite(u, v, True)

    propagate(states, dsu, non_empty_cells, stride)
    solved = solve_mrv(states, dsu, M, N)
    if solved is not None:
        states = solved

    ans = 0
    out_lines = []
    for r in range(1, M + 1):
        row_offset = r * stride
        row_chars = []
        for c in range(1, N + 1):
            s = states[row_offset + c]
            if s == 0:
                row_chars.append('#')
            else:
                cell = s.bit_length() - 1
                row_chars.append(PIPE_CHARS[cell])
                ans += (1 + (r - 1) + 1000 * (c - 1)) * BASE_TIME[cell]
        out_lines.append("".join(row_chars))

    print("\n".join(out_lines))
    print(ans)


if __name__ == "__main__":
    main(len(argv), argv) # 8752893467 (4.722 sec)