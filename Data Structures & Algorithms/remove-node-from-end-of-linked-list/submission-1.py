# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)

        def rec(prev: Optional[ListNode], curr: Optional[ListNode]) -> int:
            if not curr:
                return 0

           
            count = 1 + rec(curr, curr.next)

            if count == n:
                prev.next = curr.next

            return count

        rec(dummy, head)
        return dummy.next