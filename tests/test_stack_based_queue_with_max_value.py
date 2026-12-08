from unittest import TestCase

from structures.queue import StackBasedQueueWithMaxValue


class TestStackBasedQueueWithMaxValue(TestCase):

    def test_enqueue(self):
        queue = StackBasedQueueWithMaxValue()
        queue.enqueue(1)
        queue.enqueue(2)
        queue.enqueue(3)
        self.assertEqual([3, 2, 1], queue.as_list())

    def test_dequeue(self):
        queue = StackBasedQueueWithMaxValue()
        queue.enqueue(1)
        queue.enqueue(2)
        self.assertEqual(1, queue.dequeue())
        self.assertEqual(2, queue.dequeue())
        with self.assertRaises(IndexError):
            queue.dequeue()
        self.assertEqual([], queue.as_list())

    def test_peek(self):
        queue = StackBasedQueueWithMaxValue()
        queue.enqueue(1)
        queue.enqueue(2)
        self.assertEqual(1, queue.peek())
        self.assertEqual([2, 1], queue.as_list())
        queue.dequeue()
        queue.dequeue()
        with self.assertRaises(IndexError):
            queue.peek()

    def test_is_empty(self):
        queue = StackBasedQueueWithMaxValue()
        self.assertTrue(queue.is_empty())
        queue.enqueue(1)
        self.assertFalse(queue.is_empty())

    def test_maximum(self):
        queue = StackBasedQueueWithMaxValue()
        queue.enqueue(2)
        self.assertEqual(2, queue.maximum())
        queue.enqueue(7)
        self.assertEqual(7, queue.maximum())
        queue.enqueue(3)
        self.assertEqual(7, queue.maximum())
        queue.enqueue(1)
        self.assertEqual(7, queue.maximum())
        queue.enqueue(5)
        self.assertEqual(7, queue.maximum())
        queue.enqueue(2)
        self.assertEqual(7, queue.maximum())
        queue.enqueue(6)
        self.assertEqual(7, queue.maximum())
        queue.enqueue(2)
        self.assertEqual(7, queue.maximum())
        queue.dequeue()
        self.assertEqual(7, queue.maximum())
        queue.dequeue()
        self.assertEqual(6, queue.maximum())
        queue.dequeue()
        self.assertEqual(6, queue.maximum())
        queue.dequeue()
        self.assertEqual(6, queue.maximum())
        queue.dequeue()
        self.assertEqual(6, queue.maximum())
        queue.dequeue()
        self.assertEqual(6, queue.maximum())
        queue.dequeue()
        self.assertEqual(2, queue.maximum())
