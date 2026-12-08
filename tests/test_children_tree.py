from unittest import TestCase

from structures.tree import ChildrenTree


class TestChildrenTree(TestCase):

    def test_height(self):
        tree = ChildrenTree(1, [[], [3, 4], [], [], [0, 2]])
        self.assertEqual(3, tree.height())
