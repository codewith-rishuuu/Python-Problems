"""Boyer-Moore majority vote algorithm."""
def majority_element(values):
    candidate, count = None, 0
    for value in values:
        if count == 0:
            candidate = value
        count += 1 if value == candidate else -1
    if candidate is not None and values.count(candidate) > len(values) // 2:
        return candidate
    return None
