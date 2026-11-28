"""Enumera la extinción clásica con contacto por lado en triangulaciones centrales."""
from functools import cache
from itertools import combinations


@cache
def triangulations(left, right):
    if right-left < 2:
        return ((),)
    return tuple(
        ((left, middle, right),)+before+after
        for middle in range(left+1, right)
        for before in triangulations(left, middle)
        for after in triangulations(middle, right)
    )


def adjacencies(n, central):
    triangles = [{("V", i), ("P", i), ("P", (i-1)%n)} for i in range(n)]
    triangles.extend({("P", i) for i in triangle} for triangle in central)
    neighbors = [0]*len(triangles)
    for i, j in combinations(range(len(triangles)), 2):
        if len(triangles[i] & triangles[j]) == 2:
            neighbors[i] |= 1 << j
            neighbors[j] |= 1 << i
    return neighbors


def dual_diameter(n, neighbors):
    central = range(n, len(neighbors))
    edges = sum((neighbors[i] >> n).bit_count() for i in central)//2
    assert edges == n-3
    diameter = 0
    for i in central:
        distance = {i: 0}
        queue = [i]
        for current in queue:
            for j in central:
                if neighbors[current] & (1 << j) and j not in distance:
                    distance[j] = distance[current]+1
                    queue.append(j)
        assert len(distance) == n-2
        diameter = max(diameter, max(distance.values()))
    return diameter


def step(mask, neighbors):
    out = 0
    for i, adjacent in enumerate(neighbors):
        count = (mask & adjacent).bit_count()
        if count == 3 or (count == 2 and mask & (1 << i)):
            out |= 1 << i
    return out


def time_to_empty(initial, neighbors, limit):
    state = initial
    for generation in range(limit+1):
        if not state:
            return generation
        state = step(state, neighbors)
    raise AssertionError((initial, neighbors, limit))


def main():
    checked_triangulations = 0
    checked_states = 0
    for n in range(3, 11):
        times = []
        choices = triangulations(0, n-1)
        assert len(set(choices)) == len(choices)
        for central in choices:
            neighbors = adjacencies(n, central)
            assert [mask.bit_count() for mask in neighbors] == [1]*n+[3]*(n-2)
            diameter = dual_diameter(n, neighbors)
            expected = 2+diameter//2
            states = 1 << len(neighbors)
            assert time_to_empty(states-1, neighbors, expected) == expected
            times.append(expected)
            if n <= 7:
                for initial in range(states):
                    time_to_empty(initial, neighbors, expected)
                checked_states += states
        assert min(times) == (n-1).bit_length()
        assert max(times) == 1+(n-1)//2
        checked_triangulations += len(choices)
    assert checked_triangulations == 2055
    assert checked_states == 187_792
    print(checked_triangulations, "triangulaciones y", checked_states, "pares de triangulación y estado comprobados.")


if __name__ == "__main__":
    main()
