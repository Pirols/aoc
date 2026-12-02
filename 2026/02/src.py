import sys
from collections import Counter
from itertools import pairwise, product

waypoints = "roygbv"
waypoint_distance_matrix = {
    (x, y): (j - i - 1) % len(waypoints) + 1
    for (i, x), (j, y) in product(enumerate(waypoints), repeat=2)
}

def get_distance(program):
    return sum(waypoint_distance_matrix[p] for p in pairwise(program))


if __name__ == "__main__":
    program = sys.stdin.read().rstrip()
    print(f"Part a: {get_distance('r' + program)}")

    waypoint_counts = Counter(program)
    current_waypoint = "r"
    current_waypoint_index = 0
    new_program = ""
    while waypoint_counts:
        if waypoint_counts.get(current_waypoint, 0):
            new_program += current_waypoint * waypoint_counts[current_waypoint]
            del waypoint_counts[current_waypoint]
        else:
            for i in range(1, len(waypoints)):
                furthest_waypoint = waypoints[(current_waypoint_index - 1) % len(waypoints)]
                if waypoint_counts.get(furthest_waypoint, 0):
                    waypoint_counts[furthest_waypoint] -= 1
                    if not waypoint_counts[furthest_waypoint]:
                        del waypoint_counts[furthest_waypoint]
                    new_program += furthest_waypoint

            current_waypoint = furthest_waypoint
            current_waypoint_index = waypoints.find(current_waypoint)

    print(f"Part b: {get_distance('r' + new_program)}")
