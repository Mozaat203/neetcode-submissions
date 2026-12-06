class Node:
    def __init__(self, val = 0, prev= None, next=None, key=None):
        self.val = val
        self.prev = prev
        self.next =next
        self.key = key


class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.left = Node()
        self.right = Node()
        self.right.prev = self.left
        self.left.next = self.right

    def _remove(self, node: Node) -> None:
        previous_node = node.prev
        next_node = node.next
        previous_node.next = next_node
        next_node.prev = previous_node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self._remove(node)
        self.insert(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self._remove(node)
            self.insert(node)
        else:
            if len(self.cache) == self.capacity:
                the_first_node = self.left.next
                self._remove(the_first_node)
                del self.cache[the_first_node.key]

            new_node = Node(key=key, val=value)
            self.cache[key] = new_node
            self.insert(new_node)
        

    def insert(self, node: Node) -> None:
        the_last_node = self.right.prev
        the_last_node.next = node
        node.prev = the_last_node
        node.next = self.right
        self.right.prev = node

    


