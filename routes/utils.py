from .models import Airport

# Path + Total Distance
def get_path(node):
    """
    Returns path from root to given node and total distance
    """

    path = []
    total_distance = 0

    while node:
        path.append(node.name)
        if node.parent:
            total_distance += node.distance
        node = node.parent

    return path[::-1], total_distance

# Longest Path
def longest_path(node):
    children = node.airport_set.all()

    if not children.exists():
        return [node.name], 0

    max_path = []
    max_dist = 0

    for child in children:
        path, dist = longest_path(child)
        dist += child.distance

        if dist > max_dist:
            max_dist = dist
            max_path = path

    return [node.name] + max_path, max_dist


# Shortest Path B/W Two Nodes
def get_full_path(node):
    path = []
    while node:
        path.append(node)
        node = node.parent
    return path

def shortest_path_between(n1, n2):
    path1 = get_full_path(n1)
    path2 = get_full_path(n2)

    common = None
    path2_set = set(path2)

    # Find LCA (common ancestor)
    for node in path1:
        if node in path2_set:
            common = node
            break

    if not common:
        return None, None

    # Build full path (node objects, not names)
    path = []

    temp = n1
    while temp != common:
        path.append(temp)
        temp = temp.parent

    path.append(common)

    temp_list = []
    temp = n2

    while temp != common:
        temp_list.append(temp)
        temp = temp.parent

    path += temp_list[::-1]

    # FIND SHORTEST EDGE
    min_distance = float('inf')
    shortest_pair = None

    for i in range(len(path) - 1):
        parent = path[i]
        child = path[i + 1]

        # distance stored in child node
        if child.distance < min_distance:
            min_distance = child.distance
            shortest_pair = (parent, child)

    return shortest_pair, min_distance