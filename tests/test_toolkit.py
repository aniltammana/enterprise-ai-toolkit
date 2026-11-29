import unittest
from toolkit import retrieve


class RetrievalTests(unittest.TestCase):
    def test_relevance(self):
        self.assertEqual(retrieve('apple', ['banana', 'apple fruit']), ['apple fruit'])

    def test_empty(self):
        self.assertEqual(retrieve('', ['apple']), [])

    def test_limit(self):
        self.assertEqual(len(retrieve('apple', ['apple', 'apple fruit'], 1)), 1)
