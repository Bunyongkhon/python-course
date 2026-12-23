def clamp(value, low, high):
    if low > high:
        raise ValueError("low must not exceed high")
    return max(low, min(value, high))


def slugify(text):
    parts = text.strip().lower().split()
    return "-".join(parts)


def average(values):
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)