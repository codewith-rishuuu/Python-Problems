"""House robber dynamic programming variants."""
def rob(values):
    take = skip = 0
    for value in values:
        take, skip = skip + value, max(take, skip)
    return max(take, skip)

def rob_circular(values):
    if len(values) <= 1:
        return max(values, default=0)
    return max(rob(values[:-1]), rob(values[1:]))
