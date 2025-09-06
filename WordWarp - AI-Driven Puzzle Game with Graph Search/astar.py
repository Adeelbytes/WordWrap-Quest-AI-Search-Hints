from math import inf

class Node:
    def __init__(self, status, actions, hCost):
        self.status = status
        self.actions = actions  # list of (neighbor, cost) tuples
        self.hCost = hCost

graph = {
    'A': Node('A', [('B', 6), ('C', 9), ('E', 1)], 12),
    'B': Node('B', [('A', 6), ('E', 4), ('D', 3)], 54),
    'C': Node('C', [('A', 9), ('F', 2), ('G', 3)], 43),
    'D': Node('D', [('B', 3), ('E', 5), ('F', 7)], 14),
    'E': Node('E', [('B', 4), ('A', 1), ('D', 5), ('F', 6)], 51),
    'F': Node('F', [('C', 2), ('E', 6), ('D', 7)], 16),
    'G': Node('G', [('C', 3)], 25)
}

def returnMinimum(frontier):
    return min(frontier, key=lambda x: frontier[x][1])

def astar(graph, start, goal):
    frontier = {start: (None, 0 + graph[start].hCost)}  # parent, fCost
    g_costs = {start: 0}
    parents = {}

    explored = set()

    while frontier:
        current = returnMinimum(frontier)
        _, current_fCost = frontier.pop(current)

        if current == goal:
            parents[current] = parents.get(current, None)
            return parents

        explored.add(current)

        for neighbor, step_cost in graph[current].actions:
            tentative_gCost = g_costs[current] + step_cost

            if neighbor in explored and tentative_gCost >= g_costs.get(neighbor, inf):
                continue

            if tentative_gCost < g_costs.get(neighbor, inf):
                g_costs[neighbor] = tentative_gCost
                fCost = tentative_gCost + graph[neighbor].hCost
                frontier[neighbor] = (current, fCost)
                parents[neighbor] = current

    return None

def reconstruct_path(parents, start, goal):
    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = parents.get(current)
    path.reverse()
    return path

def main():
    start, goal = 'C', 'B'
    parents = astar(graph, start, goal)

    if parents:
        path = reconstruct_path(parents, start, goal)
        print("Path:", path)
    else:
        print("No path found")

main()