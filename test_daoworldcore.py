# test_daoworldcore.py
"""
Tests for DAOWorldCore module.
"""

import unittest
from daoworldcore import DAOWorldCore

class TestDAOWorldCore(unittest.TestCase):
    """Test cases for DAOWorldCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DAOWorldCore()
        self.assertIsInstance(instance, DAOWorldCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DAOWorldCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
