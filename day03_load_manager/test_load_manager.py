import unittest
from day03_load_manager import load_manager as lm


class TestLoadManager(unittest.TestCase):

    def setUp(self):
        lm.appliances.clear()

    def test_empty_load(self):
        self.assertEqual(lm.total_load(), 0)

    def test_add_appliance(self):
        lm.add_appliance("Fan", 75)
        self.assertEqual(lm.appliances["Fan"], 75)

    def test_total_load(self):
        lm.add_appliance("Fan", 75)
        lm.add_appliance("AC", 1500)
        self.assertEqual(lm.total_load(), 1575)

    def test_max_consumer(self):
        lm.add_appliance("Fan", 75)
        lm.add_appliance("AC", 1500)
        self.assertEqual(lm.max_consumer(), "AC")

    def test_duplicate_handling(self):
        lm.add_appliance("Fan", 75)
        result = lm.add_appliance("Fan", 100)

        self.assertEqual(result, "Duplicate appliance")
        self.assertEqual(lm.appliances["Fan"], 75)

    def test_remove_appliance(self):
        lm.add_appliance("Fan", 75)
        lm.remove_appliance("Fan")
        self.assertNotIn("Fan", lm.appliances)


if __name__ == "__main__":
    unittest.main()
