# AoC 2026

## Day 1

Part 1: Product of 3 elements with highest frequency
- O(n log n) 127 ms

Part 2: Product of 3 elements with lowest frequency
- O(n log n) 55 ms

## Day 2

Part 1: Find distance travelled
- ('roygbv' * 2).find starting from current pos
- O(n) 171 ms

Part 2: Reorder for maximum distance
- Group in reverse order 'rvbgyo'
- O(n) 66 ms, nice input has O(1) len(input)-5

## Day 3

Part 1: Count grid-aligned squares
- O(n^3) brute force 121 ms

Part 2: All rotations of squares
- O(n^4) brute force in 7700 ms
- O(trees^2) 622 ms

## Day 4

Part 1: Repeating pattern for barcode
- O(n^2) per barcode using buckets, 106 ms

Part 2: Merge all barcodes
- O(n^2) same code, 143 ms

## Day 5

Part 1: Microwave weird buttons, find all times within 3 presses
- O(ops ^ 3) 110 ms

Part 2: Find all 4 digit times
- O(1e4 * ops) 139 ms

## Day 6

Part 1: Find center of grid
- Repeatedly 'de-shell' the outer layer by degree
- O(cells = n^2) 83 ms

Part 2: Find cell in grid
- Build any grid, check all rotations & reflections
- O(cells + cells * 8) 151 ms

## Day 7

Part 1: Find SHOVEL from coordinates
- Could optimize with topo, but brute force is fast enough
- O(coords ^ 2) 791 ms

Part 2: Find X from relative coordinates
- Upper bound n^3 with Gauss-Jordan, used z3 instead
- O(?) 474 ms

## Day 8

Part 1: Compute passcode substring from seed
- Just builds the string, n = start + length
- O(n) 196 ms

Part 2: Compute start + 1e14
- O(length * log log n) 201 ms

## Day 9

Part 1: Fill in grid circuit
- (M x N) Matrix of possible values
- Brute force, while changed:
- O(M * N) 1561 ms

Part 2: Assume one cycle, complete circuit
- DFS from min possible states, update with BFS
- Use bitmask for states
- O(M * N * exp(M * N)) 4722 ms (py), 550 ms (cpp)

## Day 10

Part 1: Min path from robots to shelters
- Separate enclosures means just BFS is enough
- O(M * N) 205 ms

Part 2: All robots must move the same
- Tried BFS, passed 3/5 but close to 1M states on other 2
- Implemented A*, heuristic is dist + max(remaining dist), down to 150K states
- Branch factor <= 3, from data looks to be ~1.4 (1.2-1.6)
- O(branch factor ^ depth) 4705 ms

## Day 11

Part 1: Follow piecewise functions
- O(steps) 48 ms

Part 2: Reverse piecewise functions
- Given nice input, number of groups was about 10 orders of magnitude smaller than number of values
- O(steps * groups), 441 ms

## Day 12

Part 1: Recursive rooms maze
- DP build up the expansions from base
- Tracks a 4x4 distance state between walls up/down/left/right
- O(expansions * rooms * n^2) 839 ms
