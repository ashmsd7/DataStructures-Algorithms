# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode([0])
        tail = dummy
        left_p = list1
        right_p = list2

        while left_p and right_p:
            if left_p.val <= right_p.val:
                dummy.next = left_p
                left_p = left_p.next
            else:
                dummy.next = right_p
                right_p = right_p.next

            dummy = dummy.next
        
        if left_p:
            dummy.next = left_p
        
        if right_p:
            dummy.next = right_p

        return tail.next


        
    