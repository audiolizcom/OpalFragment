# test_opalfragment.py
"""
Tests for OpalFragment module.
"""

import unittest
from opalfragment import OpalFragment

class TestOpalFragment(unittest.TestCase):
    """Test cases for OpalFragment class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = OpalFragment()
        self.assertIsInstance(instance, OpalFragment)
        
    def test_run_method(self):
        """Test the run method."""
        instance = OpalFragment()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
