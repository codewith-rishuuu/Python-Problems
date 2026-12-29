"""Course schedule feasibility using Kahn's topological sort."""

from collections import deque


def can_finish_courses(course_count: int, prerequisites: list) -> bool:
    """Return whether all courses can be completed.

    Each prerequisite is [course, prerequisite]. Invalid course IDs raise ValueError.
    """
    if course_count < 0:
        raise ValueError("course_count cannot be negative")
    graph = [[] for _ in range(course_count)]
    indegree = [0] * course_count
    for course, prerequisite in prerequisites:
        if not (0 <= course < course_count and 0 <= prerequisite < course_count):
            raise ValueError("course IDs must be in [0, course_count)")
        graph[prerequisite].append(course)
        indegree[course] += 1
    queue = deque(i for i, degree in enumerate(indegree) if degree == 0)
    completed = 0
    while queue:
        node = queue.popleft()
        completed += 1
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    return completed == course_count
