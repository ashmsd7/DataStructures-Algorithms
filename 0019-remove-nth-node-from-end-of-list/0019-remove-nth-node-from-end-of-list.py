# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        #removing the nth node , how to do it?

        # use a pointer to find length of linked list, then traverse again to find out len - nth node from start and change its pointer reference to the next node ?

        curr = head
        length = 0

        while curr:
            length+=1
            curr = curr.next #find length of the list
        
        if n == length:
            return head.next
        
        remove = length - n #index to remove

        prev = remove - 1 #we need to reach the node that is before the target node we are looking to remove, so we can directly just change its reference to the node after target element.

        curr = head
        for _ in range(prev):
            curr = curr.next
        
        curr.next = curr.next.next

        return head

        #edge case -> if n == length meaning last node , it wouldnt have any node after it and my prev will become '-1'







        



        