from typing import Optional


def calculate_average(numbers: list[float]) -> Optional[float]:
    """Calculate the arithmetic average of a list of numbers.

    Args:
        numbers (list): A list of numeric values to average.

    Returns:
        float: The arithmetic mean of the numbers, or None if the list is empty.
    """
    if not numbers:
        return None
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user: Optional[dict[str, str]]) -> Optional[str]:
    """Retrieve and format a user's name in uppercase.

    Args:
        user (dict): A dictionary representing a user, expected to contain
            a "name" key with the user's name as a string.

    Returns:
        str: The user's name converted to uppercase, or None if the user
            is falsy or the "name" key is missing or None.
    """
    if not user:
        return None
    name = user.get("name")
    if name is None:
        return None
    return name.upper()