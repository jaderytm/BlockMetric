# test_blockmetric.py
"""
Tests for BlockMetric module.
"""

import unittest
from blockmetric import BlockMetric

class TestBlockMetric(unittest.TestCase):
    """Test cases for BlockMetric class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockMetric()
        self.assertIsInstance(instance, BlockMetric)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockMetric()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
