/*
8752893467
(0.034 sec) optimized propagate with static queue
(7.090 sec) optimized search space from B.py
*/

#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <cstdint>
#include <numeric>

using std::string, std::vector;
using std::ifstream, std::getline;
using std::cin, std::cout;

constexpr uint8_t PIPE_VERT = 1 << 0; // |
constexpr uint8_t PIPE_HORZ = 1 << 1; // -
constexpr uint8_t PIPE_F    = 1 << 2; // F
constexpr uint8_t PIPE_7    = 1 << 3; // 7
constexpr uint8_t PIPE_L    = 1 << 4; // L
constexpr uint8_t PIPE_J    = 1 << 5; // J
constexpr uint8_t ALL_PIPES = 0x3F;

constexpr uint8_t LF = PIPE_HORZ | PIPE_7 | PIPE_J;
constexpr uint8_t RT = PIPE_HORZ | PIPE_F | PIPE_L;
constexpr uint8_t UP = PIPE_VERT | PIPE_L | PIPE_J;
constexpr uint8_t DN = PIPE_VERT | PIPE_F | PIPE_7;

constexpr int DR[6][2] = {{-1, 1}, {0, 0}, {1, 0}, {1, 0}, {-1, 0}, {-1, 0}};
constexpr int DC[6][2] = {{0, 0}, {-1, 1}, {0, 1}, {0, -1}, {0, 1}, {0, -1}};
constexpr char PIPE_CHARS[6] = {'|', '-', 'F', '7', 'L', 'J'};
constexpr long long BASE_TIME[6] = {2, 3, 5, 7, 11, 13};

int M, N;
int total_circuit_cells = 0;

// Lightweight DSU with rollback support or pass-by-value
struct DSU {
    vector<int> parent;
    int components;

    DSU(int n, int active) : parent(n), components(active) {
        iota(parent.begin(), parent.end(), 0);
    }

    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    // Returns false if merging creates a premature cycle
    bool unite(int a, int b, bool allow_final_loop) {
        int ra = find(a), rb = find(b);
        if (ra == rb) {
            return allow_final_loop && (components == 1);
        }
        parent[rb] = ra;
        components--;
        return true;
    }
};

inline int cell_id(int r, int c) {
    return r * (N + 2) + c;
}

// Propagates constraints on `states` and unites newly solved cells in `dsu`.
// Returns false if a contradiction or premature cycle is detected.
bool propagate(vector<uint8_t>& states, DSU& dsu, const vector<int>& changed_seeds) {
    static vector<int> q;
    static vector<bool> in_q;
    int grid_size = (M + 2) * (N + 2);
    if (q.size() < grid_size) {
        q.resize(grid_size);
        in_q.assign(grid_size, 0);
    }

    int head = 0, tail = 0;
    auto push = [&](int idx) {
        if (states[idx] != 0 && !in_q[idx]) {
            in_q[idx] = 1;
            q[tail++] = idx;
            if (tail == q.size()) tail = 0;
        }
    };

    // Seed the queue with the neighbors of initially modified cells
    const int stride = N + 2;
    const int offsets[4] = {-1, 1, -stride, stride};
    for (int seed : changed_seeds) {
        push(seed);
        for (int off : offsets) push(seed + off);
    }

    auto is_subset = [](uint8_t sub, uint8_t sup) {
        return sub != 0 && (sub & ~sup) == 0;
    };

    while (head != tail) {
        int u = q[head++];
        if (head == q.size()) head = 0;
        in_q[u] = 0;

        uint8_t& s = states[u];
        if (s == 0) continue;

        uint8_t old_s = s;
        uint8_t lf_s = states[u - 1];
        uint8_t rt_s = states[u + 1];
        uint8_t up_s = states[u - stride];
        uint8_t dn_s = states[u + stride];

        if (!(lf_s & RT)) s &= ~LF;
        if (!(rt_s & LF)) s &= ~RT;
        if (!(up_s & DN)) s &= ~UP;
        if (!(dn_s & UP)) s &= ~DN;

        bool req_lf = is_subset(lf_s, RT);
        bool req_rt = is_subset(rt_s, LF);
        bool req_up = is_subset(up_s, DN);
        bool req_dn = is_subset(dn_s, UP);

        if ((req_lf + req_rt + req_up + req_dn) > 2) {
            // Clear remaining in_q flags before returning false
            while (head != tail) { in_q[q[head++]] = 0; if (head == q.size()) head = 0; }
            return false;
        }

        if (req_lf && req_rt) s &= PIPE_HORZ;
        if (req_lf && req_up) s &= PIPE_J;
        if (req_lf && req_dn) s &= PIPE_7;
        if (req_up && req_dn) s &= PIPE_VERT;
        if (req_up && req_rt) s &= PIPE_L;
        if (req_dn && req_rt) s &= PIPE_F;

        if (s == 0) {
            while (head != tail) { in_q[q[head++]] = 0; if (head == q.size()) head = 0; }
            return false;
        }

        if (s != old_s) {
            // Notify the 4 neighbors that `u` changed
            for (int off : offsets) push(u + off);

            // If `u` just collapsed to 1 state, unite with any solved neighbors
            if ((s & (s - 1)) == 0) {
                int p = __builtin_ctz(s);
                int r = u / stride;
                int c = u % stride;
                for (int k = 0; k < 2; ++k) {
                    int v = cell_id(r + DR[p][k], c + DC[p][k]);
                    uint8_t ns = states[v];
                    if (ns != 0 && (ns & (ns - 1)) == 0) {
                        if (!dsu.unite(u, v, true)) {
                            while (head != tail) { in_q[q[head++]] = 0; if (head == q.size()) head = 0; }
                            return false;
                        }
                    }
                }
            }
        }
    }

    return true;
}

bool solve_mrv(vector<uint8_t>& states, DSU& dsu) {
    // Pick the unsolved cell with the Minimum Remaining Values (MRV)
    int best_idx = -1;
    int min_opts = 7;

    for (int r = 1; r <= M; ++r) {
        for (int c = 1; c <= N; ++c) {
            int idx = cell_id(r, c);
            uint8_t s = states[idx];
            if (s == 0) continue;
            int cnt = __builtin_popcount(s);
            if (cnt > 1 && cnt < min_opts) {
                min_opts = cnt;
                best_idx = idx;
                if (min_opts == 2) break;
            }
        }
        if (min_opts == 2) break;
    }

    // All cells solved! Verify the entire circuit forms a single connected component
    if (best_idx == -1) {
        return dsu.components == 1;
    }

    // Propagate logical results, check for impossible board
    // if (!propagate(states, dsu, {best_idx})) return false;

    uint8_t candidates = states[best_idx];
    int r = best_idx / (N + 2);
    int c = best_idx % (N + 2);

    for (int p = 0; p < 6; ++p) {
        if (!(candidates & (1 << p))) continue;

        vector<uint8_t> next_states = states;
        DSU next_dsu = dsu;
        next_states[best_idx] = (1 << p);

        // Unite with any already-solved neighbors
        bool valid_union = true;
        for (int k = 0; k < 2; ++k) {
            int nr = r + DR[p][k];
            int nc = c + DC[p][k];
            int v = cell_id(nr, nc);
            uint8_t ns = next_states[v];
            if (ns != 0 && (ns & (ns - 1)) == 0) {
                if (!next_dsu.unite(best_idx, v, true)) {
                    valid_union = false;
                    break;
                }
            }
        }
        if (!valid_union) continue;

        if (!propagate(next_states, next_dsu, {best_idx})) continue;

        if (solve_mrv(next_states, next_dsu)) {
            states = move(next_states);
            return true;
        }
    }

    return false;
}

int main(int argc, char* argv[]) {
    std::ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string inputFile = "input.txt";
    if (argc == 2) {
        inputFile = argv[1];
    }

    ifstream infile(inputFile);
    vector<string> inpt;
    string line;
    while (getline(infile, line)) {
        if (!line.empty() && line.back() == '\r') line.pop_back();
        if (!line.empty()) inpt.push_back(line);
    }

    M = inpt.size();
    N = inpt[0].size();
    int grid_size = (M + 2) * (N + 2);

    vector<uint8_t> states(grid_size, 0);

    for (int r = 1; r <= M; ++r) {
        for (int c = 1; c <= N; ++c) {
            char ch = inpt[r - 1][c - 1];
            uint8_t mask = 0;
            switch (ch) {
                case '#': mask = 0; break;
                case '|': mask = PIPE_VERT; break;
                case '-': mask = PIPE_HORZ; break;
                case 'F': mask = PIPE_F; break;
                case '7': mask = PIPE_7; break;
                case 'L': mask = PIPE_L; break;
                case 'J': mask = PIPE_J; break;
                default:  mask = ALL_PIPES; break;
            }
            states[cell_id(r, c)] = mask;
            if (mask != 0) total_circuit_cells++;
        }
    }

    DSU dsu(grid_size, total_circuit_cells);

    // Unite initially given fixed pipes before starting propagation
    vector<int> non_empty_cells;
    for (int r = 1; r <= M; ++r) {
        for (int c = 1; c <= N; ++c) {
            int u = cell_id(r, c);
            uint8_t s = states[u];
            if (s != 0 && (s & (s - 1)) == 0) {
                int p = __builtin_ctz(s);
                for (int k = 0; k < 2; ++k) {
                    int nr = r + DR[p][k];
                    int nc = c + DC[p][k];
                    int v = cell_id(nr, nc);
                    non_empty_cells.push_back(v);
                    uint8_t ns = states[v];
                    // Only unite in one direction (u < v) during initialization
                    if (u < v && ns != 0 && (ns & (ns - 1)) == 0) {
                        dsu.unite(u, v, true);
                    }
                }
            }
        }
    }
    propagate(states, dsu, non_empty_cells);

    solve_mrv(states, dsu);

    long long ans = 0;
    for (int r = 1; r <= M; ++r) {
        for (int c = 1; c <= N; ++c) {
            uint8_t s = states[cell_id(r, c)];
            if (s == 0) {
                cout << '#';
            } else {
                int cell = __builtin_ctz(s);
                cout << PIPE_CHARS[cell];
                ans += (1LL + (r - 1) + 1000LL * (c - 1)) * BASE_TIME[cell];
            }
        }
        cout << '\n';
    }

    cout << ans << '\n';
    return 0;
}