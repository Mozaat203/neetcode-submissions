from collections import defaultdict


class Node:
    def __init__(self, val=0, prev=None, next=None, key=None, freq=1):
        self.val = val
        self.prev = prev
        self.next = next
        self.key = key
        self.freq = freq


class DoublyLinkedList:
    def __init__(self):
        self.left = Node()
        self.right = Node()
        self.right.prev = self.left
        self.left.next = self.right
        self.size = 0

    def _remove(self, node: Node) -> None:
        previous_node = node.prev
        next_node = node.next
        previous_node.next = next_node
        next_node.prev = previous_node
        self.size -= 1

    def insert(self, node: Node) -> None:
        the_last_node = self.right.prev
        the_last_node.next = node
        node.prev = the_last_node
        node.next = self.right
        self.right.prev = node
        self.size += 1


class LFUCache:
    def __init__(self, capacity: int):
        self.cache = {}
        self.freq_map = defaultdict(DoublyLinkedList)
        self.capacity = capacity
        self.min_freq = 0

    def _update_freq(self, node: Node) -> None:
        old_freq = node.freq
        self.freq_map[old_freq]._remove(node)

        if old_freq == self.min_freq and self.freq_map[old_freq].size == 0:
            self.min_freq += 1

        node.freq += 1
        self.freq_map[node.freq].insert(node)

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self._update_freq(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self._update_freq(node)
        else:
            if len(self.cache) == self.capacity:
                min_list = self.freq_map[self.min_freq]
                the_first_node = min_list.left.next
                min_list._remove(the_first_node)
                del self.cache[the_first_node.key]

            new_node = Node(key=key, val=value, freq=1)
            self.cache[key] = new_node
            self.freq_map[1].insert(new_node)
            self.min_freq = 1