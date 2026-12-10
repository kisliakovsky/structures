"""This module contains implementations of 'disjoint set' data structure"""

from abc import ABC, abstractmethod


class AbstractDisjointSet[Value](ABC):

    @abstractmethod
    def make_set(self, i: int, value: Value) -> None:
        pass

    @abstractmethod
    def find(self, i: int) -> int:
        pass

    @abstractmethod
    def union(self, i: int, j: int) -> None:
        pass

    @abstractmethod
    def as_list(self) -> list[tuple[Value, int]]:
        pass


class DisjointSet[Value](AbstractDisjointSet[Value]):
    def __init__(self, size: int):
        self.__size = size
        self.__parents: list[int | None] = [None for _ in range(size)]
        self.__ranks: list[int | None] = [None for _ in range(size)]
        self.__values: list[Value | None] = [None for _ in range(size)]

    def make_set(self, i: int, value: Value) -> None:
        if i >= self.__size:
            raise IndexError('index out of range')
        if self.__parents[i] is not None:
            raise ValueError('set already made')
        self.__parents[i] = i
        self.__values[i] = value
        self.__ranks[i] = 1

    def find(self, i: int) -> int:
        if i >= self.__size:
            raise IndexError('index out of range')
        return self.__find(i)

    def __find(self, i: int) -> int:
        parent = self.__parents[i]
        if parent is None:
            raise ValueError('item does not exist')
        if i != parent:
            parent_index = self.__parents[i]
            assert parent_index is not None
            parent = self.__find(parent_index)
            self.__parents[i] = parent
        result = self.__parents[i]
        assert result is not None
        return result

    def union(self, i: int, j: int) -> None:
        if i >= self.__size or j >= self.__size:
            raise IndexError('index out of range')
        i_root = self.__find(i)
        j_root = self.__find(j)
        i_rank = self.__ranks[i_root]
        j_rank = self.__ranks[j_root]
        assert i_rank is not None and j_rank is not None
        if i_rank > j_rank:
            self.__parents[j_root] = i_root
        elif i_rank < j_rank:
            self.__parents[i_root] = j_root
        else:
            self.__parents[j_root] = i_root
            self.__ranks[i_root] = i_rank + 1

    def as_list(self) -> list[tuple[Value, int]]:
        return self.__as_list()

    def __as_list(self) -> list[tuple[Value, int]]:
        result: list[tuple[Value, int]] = []
        for i in range(self.__size):
            value = self.__values[i]
            assert value is not None
            result.append((value, self.__find(i)))
        return result

    def __str__(self) -> str:
        return str(self.__as_list())


class DisjointSetWithMaxSum(AbstractDisjointSet[int]):
    def __init__(self, size: int):
        self.__disjoint_set: DisjointSet[int] = DisjointSet[int](size)
        self.__values: list[int | None] = [None for _ in range(size)]
        self.__max_root: int | None = None

    def make_set(self, i: int, value: int) -> None:
        self.__disjoint_set.make_set(i, value)
        self.__values[i] = value
        max_root = self.__max_root
        if max_root is None:
            self.__max_root = i
            return
        max_value = self.__values[max_root]
        assert max_value is not None
        if max_value < value:
            self.__max_root = i

    def find(self, i: int) -> int:
        return self.__disjoint_set.find(i)

    def union(self, i: int, j: int) -> None:
        if i != j:
            i_root = self.__disjoint_set.find(i)
            j_root = self.__disjoint_set.find(j)
            if i_root != j_root:
                i_value = self.__values[i_root]
                j_value = self.__values[j_root]
                assert i_value is not None and j_value is not None
                total = i_value + j_value
                self.__disjoint_set.union(i, j)
                new_root = self.__disjoint_set.find(i_root)
                old_root = j_root if new_root == i_root else i_root
                self.__values[new_root] = total
                self.__values[old_root] = 0
                max_root = self.__max_root
                assert max_root is not None
                if max_root == old_root:
                    self.__max_root = new_root
                elif max_root != new_root:
                    max_value = self.__values[max_root]
                    assert max_value is not None
                    if max_value < total:
                        self.__max_root = new_root

    def max_sum(self) -> int | None:
        max_root = self.__max_root
        if max_root is None:
            return None
        return self.__values[max_root]

    def as_list(self) -> list[tuple[int, int]]:
        return self.__disjoint_set.as_list()
