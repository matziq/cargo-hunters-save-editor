import unittest

from save_io import get_backpack_id


class GetBackpackIdTests(unittest.TestCase):
    @staticmethod
    def _save(items):
        return {
            "InventoryDto": {
                "ItemsContainerDto": {
                    "OwnerItemId": "root",
                    "Items": items,
                }
            }
        }

    def test_returns_only_inventory_page(self):
        data = self._save([{"Id": "page-1", "ParentId": "root"}])
        self.assertEqual(get_backpack_id(data), "page-1")

    def test_returns_first_of_multiple_inventory_pages(self):
        data = self._save(
            [
                {"Id": "page-3", "ParentId": "root", "Position": {"I": 2}},
                {"Id": "page-1", "ParentId": "root"},
                {"Id": "page-2", "ParentId": "root", "Position": {"I": 1}},
            ]
        )
        self.assertEqual(get_backpack_id(data), "page-1")

    def test_rejects_save_without_inventory_pages(self):
        with self.assertRaisesRegex(ValueError, "at least one inventory page"):
            get_backpack_id(self._save([]))


if __name__ == "__main__":
    unittest.main()
