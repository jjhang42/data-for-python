def give_bmi(height: list[int | float], weight: list[int | float]) -> \
            list[int | float]:
    try:
        if not all(isinstance(i, (int, float)) and i >= 0 for i in height):
            raise ValueError("the hegiht value has to be positive numbers")
        if not all(isinstance(i, (int, float)) and i >= 0 for i in weight):
            raise ValueError("the weight value has to be positive numbers")
        if len(height) != len(weight):
            raise ValueError("the lists are not same size.")
        return [(w / h ** 2) for w, h in zip(weight, height)]
    except ValueError as v:
        print("Value Error:", v)
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    try:
        if not isinstance(limit, (int, float)):
            raise ValueError("the limit value has to be numbers")
        if not all(isinstance(i, (int, float)) and i >= 0 for i in bmi):
            raise ValueError("the bmi value has to be positive numbers")
        return [(item >= limit) for item in bmi]
    except ValueError as v:
        print("Value Error:", v)
        return []


give_bmi([132, 33], [434, 33])
apply_limit([12, 2, 2, 3], 12)
