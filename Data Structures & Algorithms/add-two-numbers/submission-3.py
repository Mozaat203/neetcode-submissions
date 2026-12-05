# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        def rec(n1: Optional[ListNode], n2: Optional[ListNode], carry: int) -> Optional[ListNode]:
            # Base case: both lists exhausted and no carry left
            if not n1 and not n2 and carry == 0:
                return None
            
            # Final carry edge case: create the extra tail node when both lists are None
            if not n1 and not n2 and carry > 0:
                return ListNode(carry)
            
            # Extract current values (defaulting to 0 if one list is shorter)
            v1 = n1.val if n1 else 0
            v2 = n2.val if n2 else 0
            
            total = v1 + v2 + carry
            digit = total % 10
            next_carry = total // 10
            
            # Reuse n1 in-place if available; otherwise reuse n2 (when l2 is longer than l1)
            curr = n1 if n1 else n2
            curr.val = digit
            
            # Recurse forward to the next digits and link the returned node
            curr.next = rec(n1.next if n1 else None, n2.next if n2 else None, next_carry)
            return curr

        return rec(l1, l2, 0)