# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head) # create dummy node
        slow = fast = dummy

        for _ in range(n): # move fast n nodes away dummy 
            fast = fast.next

        while fast.next: # when fast.next == null slow is right before target node
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next # skip target node and attach to the following one

        return dummy.next # return dummy.next b/c head might be target node
        