# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        before_left = dummy

        # 1. Advance to the node immediately before position `left`
        for _ in range(left - 1):
            before_left = before_left.next

        # 2. Reverse the sub-list from `left` to `right` (right - left + 1 nodes)
        sub_tail = before_left.next
        prev = None
        curr = sub_tail
        for _ in range(right - left + 1):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 3. Stitch the left and right seams back into the main list
        before_left.next = prev   # `prev` is now `sub_head` (the original `right` node)
        sub_tail.next = curr      # `curr` is now `after_right` (the original `right + 1` node)

        return dummy.next