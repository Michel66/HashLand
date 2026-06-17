# test_hashland.py
"""
Tests for HashLand module.
"""

import unittest
from hashland import HashLand

class TestHashLand(unittest.TestCase):
    """Test cases for HashLand class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = HashLand()
        self.assertIsInstance(instance, HashLand)
        
    def test_run_method(self):
        """Test the run method."""
        instance = HashLand()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
