def add(a: int, b: int) -> int:
    return a + b


def mean(values: list[float]) -> float:
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    # The median of nothing is undefined, so fail loudly
    if not values:
        raise ValueError("median of empty list")
    # Sort a copy so the caller's list is not modified
    s = sorted(values)
    n = len(s)
    mid = n // 2
    # Odd count: the middle element is the median
    if n % 2:
        return s[mid]
    # Even count: average the two middle elements
    return (s[mid - 1] + s[mid]) / 2
