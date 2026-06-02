import unittest

from dictionary_lab import (
    add_or_update,
    create_person,
    frequency_counter,
    iterate_entries,
    lookup_value,
    remove_key,
)


class TestDictionaryLab(unittest.TestCase):
    def test_create_person(self):
        person = create_person("Amina", 20, "Python")
        self.assertEqual(person["name"], "Amina")
        self.assertEqual(person["age"], 20)
        self.assertEqual(person["course"], "Python")

    def test_lookup_value(self):
        data = {"name": "Amina", "score": 95}
        self.assertEqual(lookup_value(data, "score"), 95)
        self.assertIsNone(lookup_value(data, "missing"))

    def test_add_or_update(self):
        data = {"a": 1}
        add_or_update(data, "b", 2)
        self.assertEqual(data["b"], 2)
        add_or_update(data, "a", 5)
        self.assertEqual(data["a"], 5)

    def test_remove_key(self):
        data = {"x": 10, "y": 20}
        remove_key(data, "x")
        self.assertNotIn("x", data)
        remove_key(data, "missing")
        self.assertEqual(data, {"y": 20})

    def test_iterate_entries(self):
        data = {"name": "Amina", "age": 20}
        entries = iterate_entries(data)
        self.assertCountEqual(entries, [("name", "Amina"), ("age", 20)])

    def test_frequency_counter(self):
        items = ["apple", "banana", "apple", "orange", "banana", "apple"]
        expected = {"apple": 3, "banana": 2, "orange": 1}
        self.assertEqual(frequency_counter(items), expected)


if __name__ == "__main__":
    unittest.main()
