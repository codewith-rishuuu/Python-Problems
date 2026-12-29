"""Next greater element to the right for each array position."""
def next_greater_elements(values):
    result = [-1] * len(values)
    stack = []
    for index, value in enumerate(values):
        while stack and values[stack[-1]] < value:
            result[stack.pop()] = value
        stack.append(index)
    return result
