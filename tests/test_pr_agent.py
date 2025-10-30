import unittest
import sys
import os
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestPRAgent(unittest.TestCase):
    def test_imports(self):
        import pr_agent
        self.assertTrue(hasattr(pr_agent, 'generate_code'))
        self.assertTrue(hasattr(pr_agent, 'setup_mock_repo'))

if __name__ == '__main__':
    unittest.main()
