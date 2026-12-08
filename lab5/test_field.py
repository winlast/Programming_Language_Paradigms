import unittest
from unittest.mock import patch

from lab3.lab_python_fp.field import field, select_fields


class FieldTest(unittest.TestCase):
    def test_select_fields_preserves_zero(self):
        self.assertEqual(select_fields({"price": 0, "color": None}, ("price", "color", "title")), {"price": 0})

    def test_one_field_yields_values(self):
        self.assertEqual(list(field([{"price": 0}, {"price": None}, {}], "price")), [0])

    def test_several_fields_yield_nonempty_dicts(self):
        goods = [{"title": "Ковер", "price": 2000}, {"title": "Диван"}, {"price": None}]
        self.assertEqual(
            list(field(goods, "title", "price")),
            [{"title": "Ковер", "price": 2000}, {"title": "Диван"}],
        )

    def test_generator_selects_only_consumed_item(self):
        goods = [{"price": 0}, {"price": 20}]
        with patch("lab3.lab_python_fp.field.select_fields", wraps=select_fields) as select:
            values = field(goods, "price")
            select.assert_not_called()
            self.assertEqual(next(values), 0)
            select.assert_called_once_with(goods[0], ("price",))

    def test_requires_at_least_one_field(self):
        with self.assertRaises(AssertionError):
            list(field([{"price": 0}]))


if __name__ == "__main__":
    unittest.main()
