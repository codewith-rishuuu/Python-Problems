"""Find a feasible circular gas-station starting point."""


def can_complete_circuit(gas: list, cost: list) -> int:
    """Return a valid start index, or -1 if no circuit is possible."""
    if len(gas) != len(cost):
        raise ValueError("gas and cost must have equal lengths")
    if not gas:
        return -1
    total = current = start = 0
    for index, (fuel, expense) in enumerate(zip(gas, cost)):
        difference = fuel - expense
        total += difference
        current += difference
        if current < 0:
            start = index + 1
            current = 0
    return start if total >= 0 else -1
