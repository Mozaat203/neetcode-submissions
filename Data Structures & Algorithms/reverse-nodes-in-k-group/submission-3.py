from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        slow = dummy

        while True:
            # 1. Scout Phase: check if k nodes remain
            fast = slow
            for _ in range(k):
                fast = fast.next
                if not fast:
                    return dummy.next

            # 2. Boundary Lock & In-Place Reversal Phase
            group_next = fast.next
            old_head = slow.next

            prev = group_next
            curr = old_head
            while curr != group_next:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            # 3. Stitch & Jump Phase
            slow.next = fast
            slow = old_head