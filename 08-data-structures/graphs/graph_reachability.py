def has_path(graph, start, target, visited=None):
    if visited is None:
        visited = set()

    if start == target:
        return True

    if start in visited:
        return False

    visited.add(start)

    for neighbor in graph[start]:
        if has_path(graph, neighbor, target, visited):
            return True

    return False