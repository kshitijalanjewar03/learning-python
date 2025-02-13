# Mocking
import unittest
from unittest.mock import MagicMock, patch

class TestAPI(unittest.TestCase):
    def test_mock(self):
        mock_call = MagicMock(return_value=200)
        self.assertEqual(mock_call(), 200)
if __name__ == "__main__":
    unittest.main(exit=False)
