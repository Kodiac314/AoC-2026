#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <cstdint>

using namespace std;

// Bitmask encoding for the 6 pipe types:
// 0: '|' (1), 1: '-' (2), 2: 'F' (4), 3: '7' (8), 4: 'L' (16), 5: 'J' (32)
constexpr uint8_t PIPE_VERT = 1 << 0; // |
constexpr uint8_t PIPE_HORZ = 1 << 1; // -
constexpr uint8_t PIPE_F    = 1 << 2; // F
constexpr uint8_t PIPE_7    = 1 << 3; // 7
constexpr uint8_t PIPE_L    = 1 << 4; // L
constexpr uint8_t PIPE_J    = 1 << 5; // J
constexpr uint8_t ALL_PIPES = 0x3F;   // 0b111111

// Directional connection masks
constexpr uint8_t LF = PIPE_HORZ | PIPE_7 | PIPE_J; // Connects Left  (-7J)
constexpr uint8_t RT = PIPE_HORZ | PIPE_F | PIPE_L; // Connects Right (-FL)
constexpr uint8_t UP = PIPE_VERT | PIPE_L | PIPE_J; // Connects Up    (|LJ)
constexpr uint8_t DN = PIPE_VERT | PIPE_F | PIPE_7; // Connects Down  (|F7)

// Neighbor offsets for each pipe index (0..5)
constexpr int DR[6][2] = {
    {-1,  1}, // | : Up, Down
    { 0,  0}, // - : Left, Right
    { 1,  0}, // F : Down, Right
    { 1,  0}, // 7 : Down, Left
    {-1,  0}, // L : Up, Right
    {-1,  0}  // J : Up, Left
};
constexpr int DC[6][2] = {
    { 0,  0}, // |
    {-1,  1}, // -
    { 0,  1}, // F
    { 0, -1}, // 7
    { 0,  1}, // L
    { 0, -1}  // J
};

constexpr char PIPE_CHARS[6] = {'|', '-', 'F', '7', 'L', 'J'};
constexpr long long BASE_TIME[6] = {2, 3, 5, 7, 11, 13};

int M, N;
int sr = -1, sc = -1;
int empty_cells = 0;

vector<vector<uint8_t>> states; // Possible pipes bitmask (0 means '#')
vector<vector<int8_t>> grid;    // -2: '#', -1: '.', 0..5: fixed pipe index
vector<vector<bool>> vis;

uint8_t char_to_mask(char ch) {
    switch (ch) {
        case '#': return 0;
        case '|': return PIPE_VERT;
        case '-': return PIPE_HORZ;
        case 'F': return PIPE_F;
        case '7': return PIPE_7;
        case 'L': return PIPE_L;
        case 'J': return PIPE_J;
        default:  return ALL_PIPES; // '.'
    }
}

// Check if a neighbor is already decided (not '.' and not '#') and lacks required connection
inline bool nok(int8_t cell, uint8_t dir_mask) {
    return cell >= 0 && ((1 << cell) & dir_mask) == 0;
}

// Check if a neighbor is already decided and DOES have a connection toward (r, c)
inline bool can(int8_t cell, uint8_t dir_mask) {
    return cell >= 0 && ((1 << cell) & dir_mask) != 0;
}

// Validate placing pipe index `p` at (r, c) against already-placed neighbors
bool valid(int p, int r, int c) {
    uint8_t mask = 1 << p;

    // Check required connections
    if ((mask & LF) && nok(grid[r][c - 1], RT)) return false;
    if ((mask & RT) && nok(grid[r][c + 1], LF)) return false;
    if ((mask & UP) && nok(grid[r - 1][c], DN)) return false;
    if ((mask & DN) && nok(grid[r + 1][c], UP)) return false;

    // Check forbidden connections (neighbor pointing into us when we don't connect that way)
    if (!(mask & LF) && can(grid[r][c - 1], RT)) return false;
    if (!(mask & RT) && can(grid[r][c + 1], LF)) return false;
    if (!(mask & UP) && can(grid[r - 1][c], DN)) return false;
    if (!(mask & DN) && can(grid[r + 1][c], UP)) return false;

    return true;
}

bool dfs(int r, int c) {
    if (vis[r][c]) {
        return (r == sr && c == sc && empty_cells == 0);
    }

    vis[r][c] = true;

    if (grid[r][c] >= 0) {
        int p = grid[r][c];
        for (int k = 0; k < 2; ++k) {
            int nr = r + DR[p][k];
            int nc = c + DC[p][k];
            if (nr < 1 || nr > M || nc < 1 || nc > N) continue;
            if (!vis[nr][nc] || (nr == sr && nc == sc && empty_cells == 0)) {
                if (dfs(nr, nc)) return true;
            }
        }
        vis[r][c] = false;
        return false;
    }

    // Try all candidate pipes allowed by initial constraint propagation
    uint8_t candidates = states[r][c];
    for (int p = 0; p < 6; ++p) {
        if (!(candidates & (1 << p))) continue;
        if (!valid(p, r, c)) continue;

        grid[r][c] = p;
        empty_cells--;

        for (int k = 0; k < 2; ++k) {
            int nr = r + DR[p][k];
            int nc = c + DC[p][k];
            if (nr < 1 || nr > M || nc < 1 || nc > N) continue;
            if (!vis[nr][nc] || (nr == sr && nc == sc && empty_cells == 0)) {
                if (dfs(nr, nc)) return true;
            }
        }

        grid[r][c] = -1;
        empty_cells++;
    }

    vis[r][c] = false;
    return false;
}

int main(int argc, char* argv[]) {
    ios::sync_with_stdio(false);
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

    states.assign(M + 2, vector<uint8_t>(N + 2, 0));
    grid.assign(M + 2, vector<int8_t>(N + 2, -2));
    vis.assign(M + 2, vector<bool>(N + 2, false));

    for (int r = 1; r <= M; ++r) {
        for (int c = 1; c <= N; ++c) {
            states[r][c] = char_to_mask(inpt[r - 1][c - 1]);
        }
    }

    // 1. Constraint Propagation ("Solve easy cells")
    bool change = true;
    while (change) {
        change = false;
        for (int r = 1; r <= M; ++r) {
            for (int c = 1; c <= N; ++c) {
                uint8_t& s = states[r][c];
                if (s == 0) continue;

                // Eliminate impossible directions
                if (!(states[r][c - 1] & RT) && (s & LF)) { s &= ~LF; change = true; }
                if (!(states[r][c + 1] & LF) && (s & RT)) { s &= ~RT; change = true; }
                if (!(states[r - 1][c] & DN) && (s & UP)) { s &= ~UP; change = true; }
                if (!(states[r + 1][c] & UP) && (s & DN)) { s &= ~DN; change = true; }

                // Force mandatory shapes when two neighbors strictly point into (r, c)
                auto is_subset = [](uint8_t sub, uint8_t sup) {
                    return sub != 0 && (sub & ~sup) == 0;
                };

                bool req_lf = is_subset(states[r][c - 1], RT);
                bool req_rt = is_subset(states[r][c + 1], LF);
                bool req_up = is_subset(states[r - 1][c], DN);
                bool req_dn = is_subset(states[r + 1][c], UP);

                if (req_lf && req_rt && s != PIPE_HORZ) { s = PIPE_HORZ; change = true; }
                if (req_lf && req_up && s != PIPE_J)    { s = PIPE_J;    change = true; }
                if (req_lf && req_dn && s != PIPE_7)    { s = PIPE_7;    change = true; }
                if (req_up && req_dn && s != PIPE_VERT) { s = PIPE_VERT; change = true; }
                if (req_up && req_rt && s != PIPE_L)    { s = PIPE_L;    change = true; }
                if (req_dn && req_rt && s != PIPE_F)    { s = PIPE_F;    change = true; }
            }
        }
    }

    // 2. Initialize grid state and find DFS starting cell
    for (int r = 1; r <= M; ++r) {
        for (int c = 1; c <= N; ++c) {
            uint8_t s = states[r][c];
            if (s == 0) {
                grid[r][c] = -2; // '#'
            } else {
                if (sr == -1) {
                    sr = r;
                    sc = c;
                }
                // Check if s is a power of 2 (exactly 1 bit set -> solved)
                if ((s & (s - 1)) == 0) {
                    grid[r][c] = __builtin_ctz(s);
                } else {
                    grid[r][c] = -1; // '.'
                    empty_cells++;
                }
            }
        }
    }

    // 3. Solve remaining cells via DFS
    if (sr != -1) {
        dfs(sr, sc);
    }

    // 4. Print solved grid and compute score
    long long ans = 0;
    for (int r = 1; r <= M; ++r) {
        for (int c = 1; c <= N; ++c) {
            int8_t cell = grid[r][c];
            if (cell == -2) {
                cout << '#';
            } else if (cell == -1) {
                cout << '.';
            } else {
                cout << PIPE_CHARS[cell];
                ans += (1LL + (r - 1) + 1000LL * (c - 1)) * BASE_TIME[cell];
            }
        }
        cout << '\n';
    }

    cout << ans << '\n';
    return 0;
}