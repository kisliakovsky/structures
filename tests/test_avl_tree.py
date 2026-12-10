from unittest import TestCase

from structures.avl_tree import AvlTree


class TestAvlTree(TestCase):

    def test_add(self):
        tree = AvlTree[int]()
        tree.add(33)
        tree.add(13)
        tree.add(53)
        tree.add(11)
        tree.add(21)
        tree.add(61)
        tree.add(8)
        tree.add(9)
        self.assertEqual([8, 9, 11, 13, 21, 33, 53, 61], tree.walk_in_order())

    def test_contains(self):
        tree = AvlTree[int]()
        tree.add(33)
        tree.add(13)
        tree.add(53)
        tree.add(11)
        tree.add(21)
        tree.add(61)
        tree.add(8)
        tree.add(9)
        self.assertTrue(9 in tree)
        self.assertFalse(10 in tree)

    def test_delete(self):
        tree = AvlTree[int]()
        tree.add(33)
        tree.add(13)
        tree.add(53)
        tree.add(11)
        tree.add(21)
        tree.add(61)
        tree.add(8)
        tree.add(9)
        tree.delete(13)
        self.assertEqual([8, 9, 11, 21, 33, 53, 61], tree.walk_in_order())

    def test_sorted_insert_stays_balanced(self):
        tree = AvlTree[int]()
        for value in range(1, 16):
            tree.add(value)
        self.assertEqual(list(range(1, 16)), tree.walk_in_order())
        self.assertTrue(tree.is_balanced())

    def test_delete_keeps_balance(self):
        tree = AvlTree[int]()
        for value in [10, 5, 15, 3, 7, 12, 20, 1]:
            tree.add(value)
        for value in [20, 15, 12]:
            tree.delete(value)
        self.assertEqual([1, 3, 5, 7, 10], tree.walk_in_order())
        self.assertTrue(tree.is_balanced())
