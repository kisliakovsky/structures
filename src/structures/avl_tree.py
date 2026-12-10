"""This module contains implementation of 'AVL tree' data structure"""

from collections.abc import Iterator
from typing import Any, Protocol

from structures.stack import Stack


class _SupportsRichComparison(Protocol):
    def __lt__(self, other: Any, /) -> bool: ...

    def __le__(self, other: Any, /) -> bool: ...

    def __gt__(self, other: Any, /) -> bool: ...

    def __ge__(self, other: Any, /) -> bool: ...


class AvlTreeNode[Value: _SupportsRichComparison]:
    def __init__(
            self,
            value: Value,
            parent: 'AvlTreeNode[Value] | None',
            left_child: 'AvlTreeNode[Value] | None',
            right_child: 'AvlTreeNode[Value] | None',
            height: int,
    ) -> None:
        self.__value: Value = value
        self.__parent: AvlTreeNode[Value] | None = parent
        self.__left_child: AvlTreeNode[Value] | None = left_child
        self.__right_child: AvlTreeNode[Value] | None = right_child
        self.__height: int = height

    def __lt__(self, other: 'AvlTreeNode[Value]') -> bool:
        return self.__value < other.__value

    def __gt__(self, other: 'AvlTreeNode[Value]') -> bool:
        return self.__value > other.__value

    def balance_factor(self) -> int:
        return self.__left_height() - self.__right_height()

    def __left_height(self) -> int:
        if self.__has_left_child():
            left = self.__left_child
            assert left is not None
            return left.__height + 1
        return 0

    def __right_height(self) -> int:
        if self.__has_right_child():
            right = self.__right_child
            assert right is not None
            return right.__height + 1
        return 0

    def is_leaf(self) -> bool:
        return self.__is_leaf()

    def __is_leaf(self) -> bool:
        return not (self.__has_left_child() or self.__has_right_child())

    def has_left_child(self, child: 'AvlTreeNode[Value] | None' = None) -> bool:
        result = self.__left_child is not None
        if child is not None:
            result = self.__left_child is child
        return result

    def __has_left_child(self) -> bool:
        return self.has_left_child()

    def has_right_child(self, child: 'AvlTreeNode[Value] | None' = None) -> bool:
        result = self.__right_child is not None
        if child is not None:
            result = self.__right_child is child
        return result

    def __has_right_child(self) -> bool:
        return self.has_right_child()

    def has_parent(self) -> bool:
        return self.__has_parent()

    def __has_parent(self) -> bool:
        return self.__parent is not None

    def is_in_range(
            self,
            minimum: 'AvlTreeNode[Value] | None',
            maximum: 'AvlTreeNode[Value] | None',
    ) -> bool:
        minimum_condition = minimum is None or minimum.__value <= self.__value
        maximum_condition = maximum is None or self.__value < maximum.__value
        return minimum_condition and maximum_condition

    def bind_left_child(self, left_child: 'AvlTreeNode[Value]') -> None:
        self.__left_child = left_child
        left_child.__parent = self

    def unbind_left_child(self) -> None:
        if self.has_left_child():
            left = self.__left_child
            assert left is not None
            left.__parent = None
        self.__left_child = None

    def bind_right_child(self, right_child: 'AvlTreeNode[Value]') -> None:
        self.__right_child = right_child
        right_child.__parent = self

    def unbind_right_child(self) -> None:
        if self.has_right_child():
            right = self.__right_child
            assert right is not None
            right.__parent = None
        self.__right_child = None

    def recalculate_height(self) -> None:
        if self.__has_left_child():
            left_height = self.__left_height()
            if self.__has_right_child():
                self.__height = max(left_height, self.__right_height())
            else:
                self.__height = left_height
        else:
            if self.__has_right_child():
                self.__height = self.__right_height()
            else:
                self.__height = 0

    def swap_values(self, node: 'AvlTreeNode[Value]') -> None:
        self.__value, node.__value = node.__value, self.__value

    def left_child(self) -> 'AvlTreeNode[Value] | None':
        return self.__left_child

    def right_child(self) -> 'AvlTreeNode[Value] | None':
        return self.__right_child

    def parent(self) -> 'AvlTreeNode[Value] | None':
        return self.__parent

    def clear_parent(self) -> None:
        self.__parent = None

    def put_value(self, values: list[Value]) -> None:
        values.append(self.__value)

    def has_value(self, value: Value) -> bool:
        return self.__value == value

    def __str__(self) -> str:
        return f'Value {self.__value}, ' \
               f'Left value {self.__left_child.__value if self.__left_child is not None else None}, ' \
               f'Right value {self.__right_child.__value if self.__right_child is not None else None}, ' \
               f'Parent value {self.__parent.__value if self.__parent is not None else None} ' \
               f'Height {self.__height}'

    def __repr__(self) -> str:
        return str(self)


class AvlTree[Value: _SupportsRichComparison]:
    Node = AvlTreeNode

    def __init__(self) -> None:
        self.__size = 0
        self.__root: AvlTreeNode[Value] | None = None

    def add(self, value: Value) -> None:
        new_node: AvlTreeNode[Value] = AvlTreeNode(value, None, None, None, 0)
        if self.__size > 0:
            node = self.__root
            assert node is not None
            while not node.is_leaf():
                if node < new_node:
                    if node.has_right_child():
                        child = node.right_child()
                        assert child is not None
                        node = child
                    else:
                        break
                else:
                    if node.has_left_child():
                        child = node.left_child()
                        assert child is not None
                        node = child
                    else:
                        break
            if node < new_node:
                node.bind_right_child(new_node)
            else:
                node.bind_left_child(new_node)
            self.__rebalance_up(node)
        else:
            self.__root = new_node
        self.__size += 1

    def __contains__(self, value: Value) -> bool:
        result = False
        if self.__root is not None:
            for node in self.__walk_in_order(self.__root):
                if node.has_value(value):
                    result = True
                    break
        return result

    def delete(self, value: Value) -> None:
        node_to_delete: AvlTreeNode[Value] | None = None
        if self.__root is not None:
            for node in self.__walk_in_order(self.__root):
                if node.has_value(value):
                    node_to_delete = node
                    break
        if node_to_delete is not None:
            if node_to_delete.is_leaf():
                self.__skip_leaf(node_to_delete)
            elif node_to_delete.has_left_child() and node_to_delete.has_right_child():
                left = node_to_delete.left_child()
                assert left is not None
                prev: AvlTreeNode[Value] = left
                while prev.has_right_child():
                    right = prev.right_child()
                    assert right is not None
                    prev = right
                node_to_delete.swap_values(prev)
                node_to_delete = prev
                if node_to_delete.has_left_child():
                    child = node_to_delete.left_child()
                    assert child is not None
                    self.__skip_node(node_to_delete, child)
                else:
                    self.__skip_leaf(node_to_delete)
            elif node_to_delete.has_left_child():
                child = node_to_delete.left_child()
                assert child is not None
                self.__skip_node(node_to_delete, child)
            elif node_to_delete.has_right_child():
                child = node_to_delete.right_child()
                assert child is not None
                self.__skip_node(node_to_delete, child)
            self.__size -= 1

    def __skip_leaf(self, leaf: AvlTreeNode[Value]) -> None:
        if leaf.has_parent():
            parent = leaf.parent()
            assert parent is not None
            if parent.has_left_child(leaf):
                parent.unbind_left_child()
            else:
                parent.unbind_right_child()
            self.__rebalance_up(parent)
        else:
            self.__root = None

    def __skip_node(self, node: AvlTreeNode[Value], child: AvlTreeNode[Value]) -> None:
        if node.has_parent():
            parent = node.parent()
            assert parent is not None
            if parent.has_left_child(node):
                parent.bind_left_child(child)
            else:
                parent.bind_right_child(child)
            self.__rebalance_up(parent)
        else:
            if node.has_left_child(child):
                node.unbind_left_child()
            else:
                node.unbind_right_child()
            self.__root = child
            self.__rebalance_up(child)

    def __rebalance_up(self, node: AvlTreeNode[Value] | None) -> None:
        current = node
        while current is not None:
            current.recalculate_height()
            parent = current.parent()
            balance_factor = current.balance_factor()
            if balance_factor > 1:
                left = current.left_child()
                assert left is not None
                if left.balance_factor() < 0:
                    self.__rotate_left_and_right(current)
                else:
                    self.__rotate_right(current)
            elif balance_factor < -1:
                right = current.right_child()
                assert right is not None
                if right.balance_factor() > 0:
                    self.__rotate_right_and_left(current)
                else:
                    self.__rotate_left(current)
            current = parent

    def __rotate_left_and_right(self, z: AvlTreeNode[Value]) -> None:
        if z.has_left_child():
            x = z.left_child()
            assert x is not None
            self.__rotate_left(x)
            self.__rotate_right(z)

    def __rotate_right_and_left(self, z: AvlTreeNode[Value]) -> None:
        if z.has_right_child():
            x = z.right_child()
            assert x is not None
            self.__rotate_right(x)
            self.__rotate_left(z)

    def __rotate_left(self, x: AvlTreeNode[Value]) -> None:
        if x.has_right_child():
            y = x.right_child()
            assert y is not None
            if y.has_left_child():
                beta = y.left_child()
                assert beta is not None
                x.bind_right_child(beta)
                self.__recalculate_heights(x)
            else:
                x.unbind_right_child()
                self.__recalculate_heights(x)
            if x.has_parent():
                p = x.parent()
                assert p is not None
                if p.has_left_child(x):
                    p.bind_left_child(y)
                else:
                    p.bind_right_child(y)
                self.__recalculate_heights(p)
            else:
                y.clear_parent()
                self.__root = y
            y.bind_left_child(x)
            self.__recalculate_heights(y)

    def __rotate_right(self, y: AvlTreeNode[Value]) -> None:
        if y.has_left_child():
            x = y.left_child()
            assert x is not None
            if x.has_right_child():
                beta = x.right_child()
                assert beta is not None
                y.bind_left_child(beta)
                self.__recalculate_heights(y)
            else:
                y.unbind_left_child()
                self.__recalculate_heights(y)
            if y.has_parent():
                p = y.parent()
                assert p is not None
                if p.has_left_child(y):
                    p.bind_left_child(x)
                else:
                    p.bind_right_child(x)
                self.__recalculate_heights(p)
            else:
                x.clear_parent()
                self.__root = x
            x.bind_right_child(y)
            self.__recalculate_heights(x)

    @staticmethod
    def __recalculate_heights(node: AvlTreeNode[Value]) -> None:
        while node.has_parent():
            node.recalculate_height()
            parent = node.parent()
            assert parent is not None
            node = parent
        node.recalculate_height()

    def is_balanced(self) -> bool:
        return self.__is_balanced(self.__root)

    def __is_balanced(self, node: AvlTreeNode[Value] | None) -> bool:
        balanced = True
        if node is not None:
            if abs(node.balance_factor()) > 1:
                balanced = False
            else:
                balanced = (
                    self.__is_balanced(node.left_child())
                    and self.__is_balanced(node.right_child())
                )
        return balanced

    def walk_in_order(self) -> list[Value]:
        values: list[Value] = []
        if self.__size > 0 and self.__root is not None:
            for node in AvlTree.__walk_in_order(self.__root):
                node.put_value(values)
        return values

    @staticmethod
    def __walk_in_order(root: AvlTreeNode[Value] | None) -> Iterator[AvlTreeNode[Value]]:
        nodes = Stack[AvlTreeNode[Value]]()
        current: AvlTreeNode[Value] | None = root
        while not (nodes.is_empty() and current is None):
            while current is not None:
                nodes.push(current)
                if current.has_left_child():
                    current = current.left_child()
                else:
                    current = None
            node = nodes.pop()
            if node.has_right_child():
                current = node.right_child()
            else:
                current = None
            yield node
