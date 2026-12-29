"""Generate the power set of a list of values."""


def all_subsets(values: list) -> list:
    """Return every subset, preserving input order within each subset."""
    result = [[]]
    for value in values:
        result += [subset + [value] for subset in result]
    return result
