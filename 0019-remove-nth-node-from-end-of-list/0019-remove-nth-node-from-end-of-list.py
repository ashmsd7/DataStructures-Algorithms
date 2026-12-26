# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        #another approach -> fast and slow pointers. maintain a distance of 'n' nodes between the fast and slow pointer, so when fast reaches the end , slow will be at the node we would like to remove.

        dummy = ListNode(0)
        fast = dummy
        slow = dummy
        dummy.next = head

        for _ in range(n+1):
            fast = fast.next
        
        #now fast is at 'n' and slow at '0', but we need to reach nth node from the end which is 'len(list) - n' node. so fast -> len(list) node and slow at 'n' node is required

        while fast:
            fast = fast.next
            slow = slow.next
        
        slow.next = slow.next.next
        return dummy.next
        
