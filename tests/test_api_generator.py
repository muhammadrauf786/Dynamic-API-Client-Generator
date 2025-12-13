import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestApiGenerator(unittest.TestCase):
    def test_imports(self):
        import api_generator
        self.assertTrue(hasattr(api_generator, 'generate_api_client'))

if __name__ == '__main__':
    unittest.main()
