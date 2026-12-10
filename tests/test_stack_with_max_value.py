from unittest import TestCase

from structures.stack import StackWithMaxValue


class TestStackWithMaxValue(TestCase):

    def test_push(self):
        stack = StackWithMaxValue()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        self.assertEqual([1, 2, 3], stack.as_list())

    def test_pop(self):
        stack = StackWithMaxValue()
        stack.push(1)
        self.assertEqual(1, stack.pop())
        with self.assertRaises(IndexError):
            stack.pop()
        self.assertEqual([], stack.as_list())

    def test_peek(self):
        stack = StackWithMaxValue()
        stack.push(1)
        self.assertEqual(1, stack.peek())
        self.assertEqual([1], stack.as_list())
        stack.pop()
        with self.assertRaises(IndexError):
            stack.peek()

    def test_is_empty(self):
        stack = StackWithMaxValue()
        self.assertTrue(stack.is_empty())
        stack.push(1)
        self.assertFalse(stack.is_empty())

    def test_maximum(self):
        stack = StackWithMaxValue()
        self.assertIsNone(stack.maximum())
        stack.push(1)
        stack.push(2)
        self.assertEqual(2, stack.maximum())
        stack.pop()
        self.assertEqual(1, stack.maximum())
        stack.pop()
        self.assertIsNone(stack.maximum())
