import math

# Connect the points con Prim's algorithm
def prim(points, start):
    connected = [start]
    remaining = points.copy()
    edges = []

    while len(remaining) > 0:
        shortest = float("inf")

        # Find the path to an unconnected point
        for a in connected:
            for b in remaining:
                distance = math.dist(a, b)

                if distance < shortest:
                    shortest = distance
                    best_a = a
                    best_b = b

        # Save the connection
        edges.append((best_a, best_b))

        # Move the new point into the connected list
        connected.append(best_b)
        remaining.remove(best_b)

    return edges