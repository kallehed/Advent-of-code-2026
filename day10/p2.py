import sys
import heapq
from collections import deque


DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))

def solve_block(b):
    h = len(b)
    w = len(b[0])

    ats = []
    goals = []

    for j in range(w):
        for i in range(h):
            if b[i][j] == "@":
                ats.append((i, j))
            elif b[i][j] == "S":
                goals.append((i, j))

    # BFS from each goal.
    dist_to_S = []

    for si, sj in goals:
        dist = {(si, sj): 0}
        queue = deque([(si, sj)])

        while queue:
            i, j = queue.popleft()
            d = dist[(i, j)]

            for di, dj in DIRS:
                ni, nj = i + di, j + dj

                if (b[ni][nj] != "#" and (ni, nj) not in dist):
                    dist[(ni, nj)] = d + 1
                    queue.append((ni, nj))

        dist_to_S.append(dist)

    print("first @ dist to S", dist_to_S[0][ats[0]])

    # Initial Cartesian-product state.
    start = tuple(ats)

    # Heap entries: (heuristic, steps, positions)
    heap = [(0, 0, start)]

    visited = {start}

    while heap:
        heur, steps, positions = heapq.heappop(heap)

        nsteps = steps + 1

        for di, dj in DIRS:
            npositions = tuple(
                (ni, nj) if b[ni][nj] != "#" else (i, j)
                for i, j in positions
                for ni, nj in [(i + di, j + dj)]
            )

            # All positions have reached their respective goals.
            if all(b[i][j] == "S" for i, j in npositions):
                return nsteps

            if any(b[i][j] == "#" for i, j in npositions):
                continue

            if npositions in visited:
                continue

            visited.add(npositions)

            max_dist = max(
                dist_to_S[i][pos]
                for i, pos in enumerate(npositions)
            )

            nheur = nsteps + max_dist # IMPORTANT!!!!!

            heapq.heappush(
                heap,
                (nheur, nsteps, npositions)
            )

    return None


def main():
    blocks = [
        block.splitlines()
        for block in sys.stdin.read().strip().split("\n\n")
    ]

    block_sums = []

    for bi, b in enumerate(blocks):
        result = solve_block(b)

        print("got", result)

        if result is None:
            return

        block_sums.append(result)

    product = 1
    for x in block_sums:
        product *= x

    print(product)


if __name__ == "__main__":
    main()
