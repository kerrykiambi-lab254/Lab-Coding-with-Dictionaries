"""Dictionary lab examples and helper functions."""

from typing import Any, Dict, Iterable, List, Tuple


def create_person(name: str, age: int, course: str) -> Dict[str, Any]:
    """Create a dictionary representing a person."""
    return {
        "name": name,
        "age": age,
        "course": course,
    }


def lookup_value(data: Dict[str, Any], key: str) -> Any:
    """Return the value for the given key, or None when the key does not exist."""
    return data.get(key)


def add_or_update(data: Dict[str, Any], key: str, value: Any) -> Dict[str, Any]:
    """Add a new key-value pair or update an existing key."""
    data[key] = value
    return data


def remove_key(data: Dict[str, Any], key: str) -> Dict[str, Any]:
    """Remove a key from the dictionary if it exists."""
    if key in data:
        del data[key]
    return data


def iterate_entries(data: Dict[str, Any]) -> List[Tuple[str, Any]]:
    """Return a list of key/value pairs from the dictionary."""
    return list(data.items())


def frequency_counter(items: Iterable[Any]) -> Dict[Any, int]:
    """Build a frequency counter dictionary from an iterable."""
    counts: Dict[Any, int] = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


if __name__ == "__main__":
    person = create_person("Amina", 20, "Python")
    print("Created dictionary:", person)

    print("Lookup name:", lookup_value(person, "name"))

    add_or_update(person, "grade", "A")
    print("After adding grade:", person)

    add_or_update(person, "age", 21)
    print("After updating age:", person)

    remove_key(person, "course")
    print("After removing course:", person)

    print("Iterate entries:", iterate_entries(person))

    sample = ["apple", "banana", "apple", "orange", "banana", "apple"]
    print("Frequency counter:", frequency_counter(sample))
