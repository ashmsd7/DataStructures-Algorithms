# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """

        #in place list unc

        #maintain slow fast to find mid
        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        #reverse the second half

        prev = None
        curr = slow.next
        slow.next = None

        while curr:
            Next = curr.next
            curr.next = prev
            prev = curr
            curr = Next
        
        #head in prev

        first = head
        second = prev

        while second:
            Next_first = first.next
            Next_second = second.next
            first.next = second
            second.next = Next_first
            first = Next_first
            second = Next_second
        


        


        



        