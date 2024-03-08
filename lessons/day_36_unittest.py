# Unittest
import unittest
def add(x, y):
    return x + y
class TestAdd(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(3, 4), 7)
if __name__ == "__main__":
    unittest.main(exit=False)
