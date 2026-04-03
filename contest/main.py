def array_diff(a: list, b: list) -> list:
    b_set = set(b)
    return [x for x in a if x not in b_set]

def sum_pairs(nums: list, sum: int) -> list:
    seen = set()
    for x in nums:
        complement = sum - x
        if complement in seen:
            return [complement, x]
        seen.add(x)
    return None

def remove_duplicate_ids(obj: dict) -> dict:
    sorted_keys = sorted(obj.keys(), key=lambda k: int(k))

    claimed = set()
    result = {}

    for key in reversed(sorted_keys):
        seen_in_array = set()
        new_chars = []
        for char in obj[key]:
            if char not in seen_in_array:
                seen_in_array.add(char)
                if char not in claimed:
                    new_chars.append(char)
        result[key] = new_chars
        claimed.update(new_chars)

    return result

def lazy(n: int):
    def decorator(func):
        count = [0]

        def wrapper(*args, **kwargs):
            count[0] += 1
            if n > 0:
                if (count[0] - 1) % n == 0:
                    return func(*args, **kwargs)
                return None
            else:
                if count[0] % abs(n) == 0:
                    return None
                return func(*args, **kwargs)

        return wrapper
    return decorator
