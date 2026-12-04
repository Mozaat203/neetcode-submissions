# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visisted  = set()

        current = head

        while current:
            if current in visisted:
                return True

            visisted.add(current)
            current = current.next

        return False
