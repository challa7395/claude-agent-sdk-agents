# Utils

A collection of utility functions for common data operations.

## Functions

### `calculate_average(numbers)`

Calculates the arithmetic mean of a list of numbers.

**Parameters**

| Name | Type | Description |
|------|------|-------------|
| `numbers` | `list[float]` | A list of numeric values to average. |

**Returns**

- `float` — The arithmetic mean of the provided numbers.
- `None` — If the input list is empty.

**Example**

```python
from utils import calculate_average

calculate_average([1, 2, 3, 4, 5])  # Returns 3.0
calculate_average([])               # Returns None
```

---

### `get_user_name(user)`

Retrieves a user's name from a dictionary and returns it in uppercase.

**Parameters**

| Name | Type | Description |
|------|------|-------------|
| `user` | `dict[str, str] \| None` | A dictionary representing a user, expected to contain a `"name"` key. |

**Returns**

- `str` — The user's name converted to uppercase.
- `None` — If `user` is falsy, or if the `"name"` key is missing or `None`.

**Example**

```python
from utils import get_user_name

get_user_name({"name": "alice"})  # Returns "ALICE"
get_user_name({"name": None})     # Returns None
get_user_name({})                 # Returns None
get_user_name(None)               # Returns None
```
