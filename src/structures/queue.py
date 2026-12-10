"""This module contains implementations of 'queue' data structure"""

from abc import ABC, abstractmethod

from structures.stack import Stack, StackWithMaxValue


class AbstractQueue[Item](ABC):

    @abstractmethod
    def enqueue(self, item: Item) -> None:
        pass

    @abstractmethod
    def dequeue(self) -> Item:
        pass

    @abstractmethod
    def peek(self) -> Item:
        pass

    @abstractmethod
    def is_empty(self) -> bool:
        pass

    @abstractmethod
    def as_list(self) -> list[Item]:
        pass


class AbstractQueueWithMaxValue(AbstractQueue[int]):

    @abstractmethod
    def maximum(self) -> int | None:
        pass


class Queue[Item](AbstractQueue[Item]):
    def __init__(self, data: list[Item]) -> None:
        self.__data: list[Item] = data

    def enqueue(self, item: Item) -> None:
        self.__data.append(item)

    def dequeue(self) -> Item:
        item = self.__data[0]
        del self.__data[0]
        return item

    def peek(self) -> Item:
        return self.__data[0]

    def is_empty(self) -> bool:
        return not self.__data

    def as_list(self) -> list[Item]:
        copy = self.__data[:]
        copy.reverse()
        return copy

    def __len__(self) -> int:
        return len(self.__data)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Queue):
            return False
        return self.__data == other.__data


class FullQueueError(Exception):
    pass


class LimitedQueue[Item](AbstractQueue[Item]):
    def __init__(self, max_len: int) -> None:
        self.__queue = Queue[Item]([])
        self.__max_len = max_len

    def enqueue(self, item: Item) -> None:
        if len(self.__queue) < self.__max_len:
            self.__queue.enqueue(item)
        else:
            raise FullQueueError()

    def is_full(self) -> bool:
        return len(self.__queue) == self.__max_len

    def dequeue(self) -> Item:
        return self.__queue.dequeue()

    def peek(self) -> Item:
        return self.__queue.peek()

    def is_empty(self) -> bool:
        return self.__queue.is_empty()

    def as_list(self) -> list[Item]:
        return self.__queue.as_list()


class QueueWithMaxValue(AbstractQueueWithMaxValue):
    def __init__(self) -> None:
        self.__queue: Queue[int] = Queue[int]([])
        self.__prev_item: int | None = None
        self.__maximums: Queue[int] = Queue[int]([])

    def enqueue(self, item: int) -> None:
        if self.__prev_item is not None and self.__prev_item < item:
            maximums = Queue[int]([])
            while not self.__maximums.is_empty():
                maximum = self.__maximums.dequeue()
                if maximum >= item:
                    maximums.enqueue(maximum)
            self.__maximums = maximums
        self.__maximums.enqueue(item)
        self.__prev_item = item
        self.__queue.enqueue(item)

    def dequeue(self) -> int:
        item = self.__queue.dequeue()
        if item == self.__maximums.peek():
            self.__maximums.dequeue()
        return item

    def maximum(self) -> int | None:
        maximum = None
        if not self.__maximums.is_empty():
            maximum = self.__maximums.peek()
        return maximum

    def peek(self) -> int:
        return self.__queue.peek()

    def is_empty(self) -> bool:
        return self.__queue.is_empty()

    def as_list(self) -> list[int]:
        return self.__queue.as_list()


class StackBasedQueueWithMaxValue(AbstractQueueWithMaxValue):
    def __init__(self) -> None:
        self.__enqueue_stack = Stack[int]()
        self.__enqueue_stack_max: int | None = None
        self.__dequeue_stack = StackWithMaxValue()

    def enqueue(self, item: int) -> None:
        if self.__enqueue_stack_max is None or item > self.__enqueue_stack_max:
            self.__enqueue_stack_max = item
        self.__enqueue_stack.push(item)

    def dequeue(self) -> int:
        if self.__dequeue_stack.is_empty():
            while not self.__enqueue_stack.is_empty():
                self.__dequeue_stack.push(self.__enqueue_stack.pop())
            self.__enqueue_stack_max = None
        return self.__dequeue_stack.pop()

    def peek(self) -> int:
        if self.__dequeue_stack.is_empty():
            while not self.__enqueue_stack.is_empty():
                self.__dequeue_stack.push(self.__enqueue_stack.pop())
            self.__enqueue_stack_max = None
        return self.__dequeue_stack.peek()

    def maximum(self) -> int | None:
        if self.__enqueue_stack.is_empty():
            return None if self.__dequeue_stack.is_empty() else self.__dequeue_stack.maximum()
        if self.__dequeue_stack.is_empty():
            return self.__enqueue_stack_max
        enqueue_max = self.__enqueue_stack_max
        dequeue_max = self.__dequeue_stack.maximum()
        assert enqueue_max is not None and dequeue_max is not None
        return max(enqueue_max, dequeue_max)

    def is_empty(self) -> bool:
        return self.__enqueue_stack.is_empty() and self.__dequeue_stack.is_empty()

    def as_list(self) -> list[int]:
        dequeue_copy: list[int] = self.__dequeue_stack.as_list()[:]
        enqueue_copy = self.__enqueue_stack.as_list()[:]
        enqueue_copy.reverse()
        return dequeue_copy + enqueue_copy
