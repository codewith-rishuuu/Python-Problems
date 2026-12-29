"""Minimum cost to reach the top of a staircase."""
def min_cost_climbing_stairs(cost):
    one_step = two_steps = 0
    for price in reversed(cost):
        one_step, two_steps = price + min(one_step, two_steps), one_step
    return min(one_step, two_steps)
