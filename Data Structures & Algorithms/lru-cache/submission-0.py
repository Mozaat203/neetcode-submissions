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

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        temp = self.cache[key]

        # unlink from its current position
        previous_node = temp.prev
        next_node = temp.next
        previous_node.next = next_node
        next_node.prev = previous_node

        # move to the MRU end
        self.insert(temp)

        return temp.val
        

    def insert(self, node: Node) -> None:
        the_last_node = self.right.prev
        the_last_node.next = node
        node.prev = the_last_node
        node.next = self.right
        self.right.prev = node

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # update the node value
            self.cache[key].val = value

            # remove it from the list and update the links
            temp = self.cache[key]
            previous_node = temp.prev
            next_node = temp.next

            previous_node.next = next_node
            next_node.prev = previous_node

            # move to the MRU end
            self.insert(temp)

        else:
            if len(self.cache) == self.capacity:
                the_first_node = self.left.next
                self.left.next = the_first_node.next
                the_first_node.next.prev = self.left
                del self.cache[the_first_node.key]

            new_node = Node(key=key, val=value)
            self.cache[key] = new_node
            self.insert(new_node)


