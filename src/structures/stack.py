"""This module contains implementations of 'stack' data structure"""
import operator
from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import cast


class AbstractStack[Item](ABC):

    @abstractmethod
    def push(self, item: Item) -> None:
        pass

    @abstractmethod
    def pop(self) -> Item:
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


class Stack[Item](AbstractStack[Item]):
    def __init__(self) -> None:
        self.__data: list[Item] = []

    def push(self, item: Item) -> None:
        self.__data.append(item)

    def peek(self) -> Item:
        return self.__data[-1]

    def pop(self) -> Item:
        return self.__data.pop()

    def is_empty(self) -> bool:
        return not self.__data

    def as_list(self) -> list[Item]:
        return self.__data[:]

    def __len__(self) -> int:
        return len(self.__data)


class StackWithMaxValue(AbstractStack[int]):
    def __init__(self) -> None:
        self.__stack: Stack[int] = Stack[int]()
        self.__maximums: Stack[int] = Stack[int]()

    def push(self, item: int) -> None:
        if self.__stack.is_empty():
            self.__stack.push(item)
            self.__maximums.push(item)
        else:
            self.__stack.push(item)
            maximum = self.__maximums.peek()
            if item > maximum:
                self.__maximums.push(item)
            else:
                self.__maximums.push(maximum)

    def pop(self) -> int:
        self.__maximums.pop()
        return self.__stack.pop()

    def peek(self) -> int:
        return self.__stack.peek()

    def maximum(self) -> int | None:
        maximum = None
        if not self.__maximums.is_empty():
            maximum = self.__maximums.peek()
        return maximum

    def is_empty(self) -> bool:
        return self.__stack.is_empty()

    def as_list(self) -> list[int]:
        return self.__stack.as_list()


class ComparableStack[Item](AbstractStack[Item | None]):
    def __init__(self, comparison_operator: Callable[[Item, Item], bool]):
        self.__stack: Stack[Item | None] = Stack[Item | None]()
        self.__comparison_operator: Callable[[Item, Item], bool] = comparison_operator

    def push(self, item: Item | None) -> None:
        self.__push(item, False)

    def pop_and_push(self, item: Item | None) -> None:
        self.__push(item, True)

    def __push(self, item: Item | None, pop: bool) -> None:
        if not self.__stack.is_empty():
            last = self.__last(pop)
            if last is not None and (item is None or self.__comparison_operator(item, last)):
                self.__stack.push(last)
            else:
                self.__stack.push(item)
        else:
            self.__stack.push(item)

    def __last(self, pop: bool) -> Item | None:
        return self.__stack.pop() if pop else self.__stack.peek()

    def pop(self) -> Item | None:
        return self.__stack.pop()

    def peek(self) -> Item | None:
        return self.__stack.peek()

    def is_empty(self) -> bool:
        return self.__stack.is_empty()

    def as_list(self) -> list[Item | None]:
        return self.__stack.as_list()

    def __len__(self) -> int:
        return len(self.__stack)


class MinMaxStack[Item](AbstractStack[tuple[Item | None, Item | None]]):
    def __init__(self) -> None:
        compare_lt = cast(Callable[[Item, Item], bool], operator.lt)
        compare_gt = cast(Callable[[Item, Item], bool], operator.gt)
        self.__min_stack: ComparableStack[Item] = ComparableStack[Item](compare_lt)
        self.__max_stack: ComparableStack[Item] = ComparableStack[Item](compare_gt)

    def push(self, item: tuple[Item | None, Item | None]) -> None:
        minimum, maximum = item
        self.__min_stack.push(minimum)
        self.__max_stack.push(maximum)

    def pop_and_push(self, item: tuple[Item | None, Item | None]) -> None:
        minimum, maximum = item
        self.__min_stack.pop_and_push(minimum)
        self.__max_stack.pop_and_push(maximum)

    def pop(self) -> tuple[Item | None, Item | None]:
        return self.__min_stack.pop(), self.__max_stack.pop()

    def peek(self) -> tuple[Item | None, Item | None]:
        return self.__min_stack.peek(), self.__max_stack.peek()

    def is_empty(self) -> bool:
        return self.__min_stack.is_empty() and self.__max_stack.is_empty()

    def as_list(self) -> list[tuple[Item | None, Item | None]]:
        minimums = self.__min_stack.as_list()
        maximums = self.__max_stack.as_list()
        items = []
        for i, minimum in enumerate(minimums):
            items.append((minimum, maximums[i]))
        return items

    def __len__(self) -> int:
        return len(self.__min_stack)
